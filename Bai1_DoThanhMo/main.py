with open("input.txt", "r") as file:
    du_lieu = file.read().split()

N = int(du_lieu[0])
print(f"N số nguyên :{N}")
K = int(du_lieu[1])
print(f"Số nguyên K:{K}")

a = []
for x in du_lieu[2:]:
    gia_tri = int(x)
    a.append(gia_tri)
print(f"Những số nguyên cần xét:{a}")

da_gap = {}
ket_qua = "-1"
for i in range(N):
    so_hien_tai = a[i]
    so_can_tim = K - so_hien_tai

    if so_can_tim in da_gap:
        vi_tri_truoc = da_gap[so_can_tim]
        ket_qua = str(vi_tri_truoc) + " " + str(i)
        break

    da_gap[so_hien_tai] = i
  
print("Kết quả:", ket_qua)
print("Những số đã gặp:", da_gap)

with open("output.txt", "w") as file:
    file.write(ket_qua)