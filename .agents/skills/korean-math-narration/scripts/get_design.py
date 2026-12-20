"""Download just the INT4 VoiceDesign data. Pin, verify and reuse matching files."""
from pathlib import Path
import hashlib, urllib.request, json, os, concurrent.futures, time
repo="wavekat/Qwen3-TTS-1.7B-VoiceDesign-ONNX"
rev="62c7863a68800d72bcee4f2931148c441571ace7"
root=Path.home()/'.cache'/'math-narration'/rev
def main():
    d=json.load(urllib.request.urlopen('https://huggingface.co/api/models/'+repo+'/revision/'+rev+'?blobs=true',timeout=24))
    assert d["sha"]==rev
    keys={f["rfilename"]:f for f in d["siblings"] if f["rfilename"].startswith(('int4/','embeddings/')) or f["rfilename"] in ('config.json','tokenizer/tokenizer.json','README.md')}
    repeat=keys.pop('int4/talker_prefill.onnx.data')
    assert repeat["lfs"]["sha256"]==keys['int4/talker_decode.onnx.data']['lfs']['sha256']
    def get(k):
        dst=root/k
        assert dst.resolve().is_relative_to(root.resolve())
        dst.parent.mkdir(parents=True,exist_ok=True)
        tmp=dst.with_suffix(dst.suffix+'.part')
        f=keys[k]
        n=f['size']
        if dst.is_file() and dst.stat().st_size==n: return
        for attempt in range(3):
            try:
                h=hashlib.sha256() if 'lfs' in f else hashlib.sha1(('blob %d\0'%n).encode())
                with urllib.request.urlopen('https://huggingface.co/'+repo+'/resolve/'+rev+'/'+k,timeout=38) as r,tmp.open('wb') as out:
                    while chunk:=r.read(1024**2):
                        h.update(chunk)
                        out.write(chunk)
                assert tmp.stat().st_size==n and h.hexdigest()==(f["lfs"]["sha256"] if 'lfs' in f else f['blobId'])
                tmp.replace(dst)
                print(k,n//1000000,'MB OK',flush=True)
                return
            except Exception as ex:
                print(k,type(ex).__name__,str(ex)[:75],flush=True)
                if attempt==2: raise
                time.sleep(1+attempt)
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        list(pool.map(get,sorted(keys,key=lambda k:-keys[k]['size'])))
    duplicate=root/'int4/talker_prefill.onnx.data'
    if not duplicate.exists():os.link(root/'int4/talker_decode.onnx.data',duplicate)
    print(root,flush=True)
if __name__=='__main__':main()
