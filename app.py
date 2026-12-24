import streamlit as st

#1. Tạo DataFrame
import pandas as pd
import matplotlib.pyplot as plt

du_lieu = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua_ky": [7.5, 8, 6, 9, 7, 5.5, 8.5, 6.5, 7.5, 9],
    "Cuoi_ky": [8, 8, 6.5, 9, 7, 5.5, 8.5, 7, 7.5, 9.5]
}
df = pd.DataFrame(du_lieu)

#2. Tính điểm tổng kết
df["Tong_ket"] = 0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]
df["Tong_ket"] = df["Tong_ket"].round(2)

#3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

#4. Thống kê
diem_tb = round(df["Tong_ket"].mean(), 2)
cao_nhat = df[df["Tong_ket"] == df["Tong_ket"].max()]
thap_nhat = df[df["Tong_ket"] == df["Tong_ket"].min()]
so_dat = len(df[df["Tong_ket"] >= 5])

#5. Hiển thị trên web
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Bảng điểm")
bang = df.copy()
bang.columns = ["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ", "Tổng kết", "Xếp loại"]
st.dataframe(bang)

st.write("Điểm trung bình lớp:", diem_tb)
st.write("Sinh viên cao nhất:")
st.dataframe(cao_nhat)
st.write("Sinh viên thấp nhất:")
st.dataframe(thap_nhat)
st.write("Số sinh viên đạt:", so_dat)

#6. Chọn sinh viên
ten = st.selectbox("Chọn sinh viên", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten]
st.write("Chuyên cần:", sv["Chuyen_can"].values[0])
st.write("Giữa kỳ:", sv["Giua_ky"].values[0])
st.write("Cuối kỳ:", sv["Cuoi_ky"].values[0])
st.write("Tổng kết:", sv["Tong_ket"].values[0])
st.write("Xếp loại:", sv["Xep_loai"].values[0])

#7. Biểu đồ
plt.figure(figsize=(10, 5))
plt.bar(df["Ho_ten"], df["Tong_ket"])
plt.title("Điểm tổng kết của 10 sinh viên")
plt.xlabel("Sinh viên")
plt.ylabel("Điểm")
st.pyplot(plt.gcf())

#8. Người tạo (sửa thành thông tin của bạn)
st.caption("Họ tên: Lâm Minh Phát - MSSV: 052208000685")
