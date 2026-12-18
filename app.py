
#Xây dựng giao diện Web App bằng Streamlit
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
#Thiết lập tiêu đề trang web
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
#Tạo dữ liệu sinh viên
data = {
    "họ tên": [
        "Nguyen Minh Anh",
        "Tran Quoc Bao",
        "Le Hoang Chi",
        "Pham Duc Dung",
        "Vo Ngoc Ha",
        "Dang Thuy Lan",
        "Nguyen Gia Minh",
        "Tran Nhat Nam",
        "Phan Minh Phuc",
        "Hoang Anh Tuan"],
    "chuyên cần": [9.0, 8.0, 7.0, 6.0, 9.5, 5.0, 8.5, 4.0, 7.5, 6.5],
    "giữa kì": [8.5, 7.5, 6.5, 5.5, 9.0, 4.5, 8.0, 4.5, 7.0, 6.0],
    "cuối kì": [9.0, 8.0, 7.0, 6.0, 9.5, 4.0, 8.5, 5.0, 7.5, 6.5]}
df = pd.DataFrame(data)
#Tính điểm tổng kết
df["tổng kết"] = (
    df["chuyên cần"] * 0.2
    + df["giữa kì"] * 0.3
    + df["cuối kì"] * 0.5)
#Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["xếp loại"] = df["tổng kết"].apply(xep_loai)

# 5. Hiển thị bảng điểm
st.subheader("BẢNG ĐIỂM SINH VIÊN")

bang_diem = df.rename(columns={
    "họ tên": "Họ tên",
    "chuyên cần": "Chuyên cần",
    "giữa kì": "Giữa kỳ",
    "cuối kì": "Cuối kỳ",
    "tổng kết": "Tổng kết",
    "xếp loại": "Xếp loại"})
st.dataframe(bang_diem, width="stretch")
#Thống kê kết quả học tập
diem_trung_binh = df["tổng kết"].mean()
diem_cao_nhat = df["tổng kết"].max()
diem_thap_nhat = df["tổng kết"].min()
so_sinh_vien_dat = (df["tổng kết"] >= 5).sum()

st.subheader("THỐNG KÊ KẾT QUẢ")

cot1, cot2, cot3, cot4 = st.columns(4)

cot1.metric("Điểm trung bình", round(diem_trung_binh, 2))
cot2.metric("Điểm cao nhất", round(diem_cao_nhat, 2))
cot3.metric("Điểm thấp nhất", round(diem_thap_nhat, 2))
cot4.metric("Số sinh viên đạt", so_sinh_vien_dat)

#Chọn sinh viên để xem thông tin
st.subheader("TRA CỨU ĐIỂM SINH VIÊN")
ten_duoc_chon = st.selectbox(
    "Chọn sinh viên:",
    df["họ tên"]
)

sinh_vien = df[df["họ tên"] == ten_duoc_chon].iloc[0]

st.write("**Họ tên:**", sinh_vien["họ tên"])
st.write("**Điểm chuyên cần:**", sinh_vien["chuyên cần"])
st.write("**Điểm giữa kỳ:**", sinh_vien["giữa kì"])
st.write("**Điểm cuối kỳ:**", sinh_vien["cuối kì"])
st.write("**Điểm tổng kết:**", round(sinh_vien["tổng kết"], 2))
st.write("**Xếp loại:**", sinh_vien["xếp loại"])

# 8. Vẽ biểu đồ điểm tổng kết
st.subheader("BIỂU ĐỒ ĐIỂM TỔNG KẾT")

fig, ax = plt.subplots(figsize=(12, 6))

ax.bar(df["họ tên"], df["tổng kết"])
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

st.pyplot(fig)

#Thông tin người thực hiện
st.markdown("---")
st.caption("Người thực hiện: Nguyễn Đào Phương Uyên - MSSV:042308000068")
