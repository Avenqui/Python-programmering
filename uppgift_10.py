in_lst = [4, 7, 5.4, 8.3, 9]

print(in_lst)

medelvärde = sum(in_lst) / len(in_lst)

print(medelvärde)

out_lst = []
for out in in_lst:
    if out > medelvärde:
        out_lst.append(out)
    else:
        continue

print(out_lst)
