
# ==========================================
# QUAN LY DIEM SINH VIEN
# ==========================================

# #1. Khai bao thu vien
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# #2. Tao du lieu sinh vien
data = {
    'Ho_ten': [
        'Nguyen Van An',
        'Tran Thi Binh',
        'Le Hoang Nam',
        'Pham Minh Anh',
        'Ho Thi Lan',
        'Nguyen Duc Huy',
        'Tran Quoc Bao',
        'Le Thi Mai',
        'Pham Thanh Tung',
        'Vo Ngoc Ha'
    ],
    'Chuyen_can': [9, 8, 10, 7, 8, 9, 6, 10, 7, 8],
    'Giua_ky': [8, 7, 9, 6, 8, 9, 5, 9, 7, 8],
    'Cuoi_ky': [9, 8, 9, 7, 7, 10, 6, 8, 6, 9]
}

df = pd.DataFrame(data)

# #3. Tinh diem tong ket
df['Tong_ket'] = (
    0.2 * df['Chuyen_can']
    + 0.3 * df['Giua_ky']
    + 0.5 * df['Cuoi_ky']
).round(2)

# #4. Xep loai sinh vien
def xep_loai(diem):
    if diem >= 8.5:
        return 'Gioi'
    elif diem >= 7:
        return 'Kha'
    elif diem >= 5:
        return 'Trung binh'
    else:
        return 'Yeu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)

# #5. Cau hinh giao dien
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="📚",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê kết quả học tập")

# #6. Hien thi bang diem
st.header("1. Bảng điểm sinh viên")

st.dataframe(
    df.rename(columns={
        'Ho_ten': 'Họ và tên',
        'Chuyen_can': 'Chuyên cần',
        'Giua_ky': 'Giữa kỳ',
        'Cuoi_ky': 'Cuối kỳ',
        'Tong_ket': 'Tổng kết',
        'Xep_loai': 'Xếp loại'
    }),
    use_container_width=True
)

# #7. Thong ke
st.header("2. Thống kê kết quả học tập")

diem_tb = df['Tong_ket'].mean()
sv_cao_nhat = df.loc[df['Tong_ket'].idxmax()]
sv_thap_nhat = df.loc[df['Tong_ket'].idxmin()]
so_sv_dat = (df['Tong_ket'] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Điểm cao nhất", sv_cao_nhat['Tong_ket'])
col3.metric("Điểm thấp nhất", sv_thap_nhat['Tong_ket'])
col4.metric("Số sinh viên đạt", int(so_sv_dat))

st.write("**Sinh viên có điểm cao nhất:**",
         sv_cao_nhat['Ho_ten'])

st.write("**Sinh viên có điểm thấp nhất:**",
         sv_thap_nhat['Ho_ten'])

# #8. Chon sinh vien
st.header("3. Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df['Ho_ten']
)

sv = df[df['Ho_ten'] == ten_sv].iloc[0]

st.write("### Kết quả học tập của", ten_sv)

col1, col2, col3 = st.columns(3)

col1.metric("Chuyên cần", sv['Chuyen_can'])
col2.metric("Giữa kỳ", sv['Giua_ky'])
col3.metric("Cuối kỳ", sv['Cuoi_ky'])

st.write("**Điểm tổng kết:**", sv['Tong_ket'])
st.write("**Xếp loại:**", sv['Xep_loai'])

# #9. Ve bieu do
st.header("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(12, 5))

ax.bar(df['Ho_ten'], df['Tong_ket'])

ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")
ax.set_xlabel("Họ và tên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)

plt.xticks(rotation=45, ha='right')
ax.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# #10. Thong tin nguoi tao
st.markdown("---")

st.caption("Người thực hiện: Nguyễn Thị Quế Trâm")
st.caption("MSSV: [082308010427]")
