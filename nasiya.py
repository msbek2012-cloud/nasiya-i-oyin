narx = int(input("Mahsulot narxini kiriting (so'm): "))
oylar = int(input("Necha oyga bo'lib to'lanadi: "))

oylik = narx // oylar
qoldiq = narx

for oy in range(1, oylar + 1):  # sikl: har oy uchun
    tolov = qoldiq if oy == oylar else oylik
    qoldiq -= tolov
    tolov_str = f"{tolov:,}".replace(",", " ")
    qoldiq_str = f"{qoldiq:,}".replace(",", " ")
    print(f"{oy}-oy: {tolov_str} so'm to'landi, qoldi {qoldiq_str} so'm")
