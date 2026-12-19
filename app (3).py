import streamlit as st
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.markdown("---")

data = [
    {"Họ tên": "Nguyễn Văn An", "Chuyên cần": 9.0, "Giữa kỳ": 8.5, "Cuối kỳ": 8.0},
    {"Họ tên": "Trần Thị Bình", "Chuyên cần": 10.0, "Giữa kỳ": 9.0, "Cuối kỳ": 9.5},
    {"Họ tên": "Lê Hoàng Cường", "Chuyên cần": 7.0, "Giữa kỳ": 5.5, "Cuối kỳ": 4.0},
    {"Họ tên": "Phạm Minh Dung", "Chuyên cần": 8.5, "Giữa kỳ": 7.0, "Cuối kỳ": 7.5},
    {"Họ tên": "Hoàng Quốc Em", "Chuyên cần": 6.0, "Giữa kỳ": 4.0, "Cuối kỳ": 3.5},
    {"Họ tên": "Võ Thị Xuân Thảo", "Chuyên cần": 10.0, "Giữa kỳ": 8.8, "Cuối kỳ": 9.0},
    {"Họ tên": "Đặng Văn Giang", "Chuyên cần": 8.0, "Giữa kỳ": 6.5, "Cuối kỳ": 6.0},
    {"Họ tên": "Bùi Thị Hoa", "Chuyên cần": 9.5, "Giữa kỳ": 7.5, "Cuối kỳ": 8.0},
    {"Họ tên": "Ngô Khôi Nguyên", "Chuyên cần": 8.5, "Giữa kỳ": 8.0, "Cuối kỳ": 7.0},
    {"Họ tên": "Lê Phùng Trà My", "Chuyên cần": 9.0, "Giữa kỳ": 6.0, "Cuối kỳ": 6.5},
]

df = pd.DataFrame(data)
df["Tổng kết"] = (df["Chuyên cần"] * 0.1 + df["Giữa kỳ"] * 0.3 + df["Cuối kỳ"] * 0.6).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Không đạt"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

st.subheader("1. Bảng điểm lớp học")
st.dataframe(df, use_container_width=True, hide_index=True)

st.subheader("2. Thống kê tổng quan")
diem_tb = df["Tổng kết"].mean()
sv_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
sv_thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = (df["Tổng kết"] >= 5.0).sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
col2.metric("Số sinh viên đạt", f"{so_sv_dat} / {len(df)}")
col3.metric("Điểm cao nhất", f"{sv_cao_nhat['Tổng kết']:.2f}", delta=sv_cao_nhat["Họ tên"], delta_color="off")
col4.metric("Điểm thấp nhất", f"{sv_thap_nhat['Tổng kết']:.2f}", delta=sv_thap_nhat["Họ tên"], delta_color="off")

st.markdown("---")
st.subheader("3. Tra cứu chi tiết sinh viên")
selected_student = st.selectbox("Chọn sinh viên để xem điểm chi tiết:", df["Họ tên"])
student_info = df[df["Họ tên"] == selected_student].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", f"{student_info['Chuyên cần']:.1f}")
c2.metric("Giữa kỳ", f"{student_info['Giữa kỳ']:.1f}")
c3.metric("Cuối kỳ", f"{student_info['Cuối kỳ']:.1f}")
c4.metric("Điểm tổng kết", f"{student_info['Tổng kết']:.2f}")
c5.metric("Xếp loại", student_info["Xếp loại"])

st.markdown("---")
st.subheader("4. Biểu đồ cột điểm tổng kết")
st.bar_chart(df.set_index("Họ tên")[["Tổng kết"]], color="#2E86C1")
# 2. TÍNH ĐIỂM TỔNG KẾT

df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
)

# Hiển thị bảng điểm
display(df)
