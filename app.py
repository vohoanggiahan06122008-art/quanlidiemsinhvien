import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="QUẢN LÝ ĐIỂM SINH VIÊN", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

ho_ten = ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"]
chuyen_can = [8.0, 8.5, 7.0, 9.0, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5]
giua_ky = [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.0, 9.0]
cuoi_ky = [8.0, 8.5, 6.5, 9.5, 7.0, 6.0, 8.5, 7.0, 7.5, 9.5]

def tinh_tong_ket(cc, gk, ck):
    tong = 0.2 * cc + 0.3 * gk + 0.5 * ck
    return round(tong, 2)

def xep_loai_sv(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

tong_ket_list = [tinh_tong_ket(chuyen_can[i], giua_ky[i], cuoi_ky[i]) for i in range(len(ho_ten))]
xep_loai_list = [xep_loai_sv(diem) for diem in tong_ket_list]

df = pd.DataFrame({
    "Họ tên": ho_ten,
    "Chuyên cần": chuyen_can,
    "Giữa kỳ": giua_ky,
    "Cuối kỳ": cuoi_ky,
    "Tổng kết": tong_ket_list,
    "Xếp loại": xep_loai_list,
})

st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

diem_tb = round(sum(tong_ket_list) / len(tong_ket_list), 2)
idx_max = tong_ket_list.index(max(tong_ket_list))
idx_min = tong_ket_list.index(min(tong_ket_list))
so_dat = sum(1 for d in tong_ket_list if d >= 5.0)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", diem_tb)
c2.metric("Cao nhất", f"{ho_ten[idx_max]} ({tong_ket_list[idx_max]})")
c3.metric("Thấp nhất", f"{ho_ten[idx_min]} ({tong_ket_list[idx_min]})")
c4.metric("Số SV đạt (>= 5)", so_dat)

st.subheader("Tra cứu chi tiết sinh viên")
sv_chon = st.selectbox("Chọn sinh viên", ho_ten)
row = df[df["Họ tên"] == sv_chon].iloc[0]
st.write(
    f"- **Chuyên cần:** {row['Chuyên cần']} | "
    f"**Giữa kỳ:** {row['Giữa kỳ']} | "
    f"**Cuối kỳ:** {row['Cuối kỳ']} | "
    f"**Tổng kết:** {row['Tổng kết']} | "
    f"**Xếp loại:** {row['Xếp loại']}"
)

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(ho_ten, tong_ket_list)
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ và tên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
st.pyplot(fig)

st.markdown(
    "<small>Người tạo: Võ Hoàng Gia Hân - MSSV: [Điền MSSV của bạn]</small>",
    unsafe_allow_html=True,
)[cite: 1, 2, 4, 5, 6, 7, 8]
