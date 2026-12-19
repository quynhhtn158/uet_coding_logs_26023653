def danh_sach(a):
  m = {}
  for i in a:
    if i in m:
      m[i] += 1
    else:
      m[i] = 1
so_nhieu_nhat = a[0]
so_lan_xuat_hien = 0
for i in m:
  if m[i] > so_lan_xuat_hien:
    so_lan_xuat_hien = m[i]
    so_nhieu_nhat = i
print(so_nhieu_nhat,"xuất hiện nhiều nhất,sớm nhất,",so_lan_xuat_hien)
  
  
  