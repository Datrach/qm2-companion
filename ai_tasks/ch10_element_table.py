# Chương 10: bảng do AI ghi lại từ trí nhớ, không tra cứu, rồi đối chiếu với số liệu có nguồn ở figures/ch10_element_data.csv
import csv, re, pathlib
I = [13.60, 24.59, 5.39, 9.32, 8.30, 11.26, 14.53, 13.62, 17.42, 21.56, 5.14, 7.65, 5.99, 8.15, 10.49, 10.36, 12.97, 15.76,
     4.34, 6.11, 6.56, 6.83, 6.75, 6.77, 7.43, 7.90, 7.88, 7.64, 7.73, 9.39, 6.00, 7.90, 9.79, 9.75, 11.81, 14.00,
     4.18, 5.69, 6.22, 6.63, 6.76, 7.09, 7.28, 7.36, 7.46, 8.34, 7.58, 8.99, 5.79, 7.34, 8.61, 9.01, 10.45, 12.13]
r = [31, 28, 128, 96, 84, 76, 71, 66, 57, 58, 166, 141, 121, 111, 107, 105, 102, 106, 203, 176, 170, 160, 153, 139, 139, 132, 126, 124, 132, 122, 122, 120, 119, 120, 120, 116,
     220, 195, 190, 175, 164, 154, 147, 146, 142, 139, 145, 144, 142, 139, 139, 138, 139, 140]
d4 = {39: "4d1 5s2", 40: "4d2 5s2", 41: "4d4 5s1", 42: "4d5 5s1", 43: "4d5 5s2", 44: "4d7 5s1", 45: "4d8 5s1", 46: "4d10", 47: "4d10 5s1", 48: "4d10 5s2"}
def cau_hinh(Z):
    s = []; 
    for o, n in (("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6), ("4s", 2), ("3d", 10), ("4p", 6)):
        k = min(n, Z); Z -= k
        if k: s.append([o, k])
    return s, Z
goc = {int(d[0]): d for d in csv.reader(open(pathlib.Path(__file__).parent/".."/"figures"/"ch10_element_data.csv", encoding="utf-8")) if d[0].isdigit()}
def mo(s, goc):                                # khai triển kí hiệu [Ar]
    m = re.match(r"\[(\w+)\] *", s)
    if m: s = mo(next(d[6] for d in goc.values() if d[1] == m[1]), goc) + " " + s[m.end():]
    return s
lech = []; sai_ch = []
for Z in range(1, 55):
    s, du = cau_hinh(Z); ch = dict(map(tuple, s))
    if Z in (24, 29): ch["4s"] = 1; ch["3d"] += 1
    if Z > 36:
        duoi = d4.get(Z) or ("5s%d" % (Z - 36) if Z < 39 else "4d10 5s2 5p%d" % (Z - 48)); ch.update({x[:2]: int(x[2:]) for x in duoi.split()})
    assert sum(ch.values()) == Z, Z
    that = {x[:2]: int(x[2:]) for x in mo(goc[Z][6], goc).split()}
    if {k: v for k, v in ch.items() if v} != that: sai_ch.append((Z, ch, that))
    for ten, a, b in (("I", I[Z-1], goc[Z][3]), ("r", r[Z-1], goc[Z][2])):
        b = float(re.sub(r"[^\d.]", "", b))
        if abs(a - b) > (.011 if ten == "I" else .5): lech.append((goc[Z][1], ten, a, b))
print("54 nguyên tố, tổng số điện tử đúng, cấu hình khác nguồn:", sai_ch); print("giá trị khác nguồn:", lech)
print("Be > B:", I[3] > I[4], ", N > O:", I[6] > I[7])
