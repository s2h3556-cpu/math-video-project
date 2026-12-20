from short import ids,begins,ends2,L,Path
def stamp(t):
 s,ms=divmod(round(t*1000),1000)
 return f"00:{s//60:02}:{s%60:02},{ms:03}"
s="\n\n".join(f"{j+1}\n{stamp(begins[j])} --> {stamp(ends2[j])}\n{L[i][1]}" for j,i in enumerate(ids))
Path("../쇼츠_어디까지 제곱할까.srt").write_text(s+"\n",encoding="utf8")
print(s)
