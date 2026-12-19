def danh_sach(a):
  m = {}
  for i in a:
    if i in m:
      m[i] += 1
    else:
      m[i] = 1
   so_xuat_hien_nhieu_nhat = a[0]
   so_lan = 0
   for i in m:
     if m[i] > so_xuat_hien_nhieu_nhat:
       so_xuat_hien_nhieu_nhat = m[i]
       so_lan = i
   print(so_xuat_hien_nhieu_nhat,"xuat hien nhieu nhat, som nhat",so_lan,"lan")
  
  