import os
from transformers import MarianMTModel, MarianTokenizer

print("1. Dang nap mo hinh AI dich Trung -> Viet...")
print("(Lan dau chay se mat 1-2 phut de tai goi ngon ngu 300MB ve may)")

model_name = "Helsinki-NLP/opus-mt-zh-vi"
tokenizer = MarianTokenizer.from_pretrained(model_name)
model = MarianMTModel.from_pretrained(model_name)

input_file = "truyen_trung.txt"
output_file = "truyen_viet.txt"

if not os.path.exists(input_file):
    print("\nLOI: Khong tim thay file 'truyen_trung.txt'!")
    print("Ban hay copy file truyen vao thu muc DichTruyen va doi ten thanh truyen_trung.txt nhe.")
    input("\nNhan Enter de thoat...")
    exit()

with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

print(f"\n2. Bat dau dich {len(lines)} dong...")
with open(output_file, "w", encoding="utf-8") as out:
    for i, line in enumerate(lines):
        text = line.strip()
        if not text:
            out.write("\n")
            continue
        inputs = tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
        translated = model.generate(**inputs)
        result = tokenizer.decode(translated[0], skip_special_tokens=True)
        out.write(result + "\n")
        if (i + 1) % 10 == 0:
            print(f"Da dich xong {i + 1}/{len(lines)} dong...")

print("\n=== HOAN THANH! ===")
print("Mo file 'truyen_viet.txt' trong thu muc DichTruyen de doc nhe.")
input("\nNhan Enter de thoat...")
