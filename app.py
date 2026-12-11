import streamlit as st
import time

letter_codes = {
    "A": [1, 13, 25, 37, 49],
    "B": [2, 14, 26, 38],
    "C": [3, 15, 27, 39],
    "D": [4, 16, 28, 40],
    "E": [5, 17, 29, 41],
    "F": [6, 18, 30, 42],
    "G": [7, 19, 31, 43],
    "H": [8, 20, 32, 44],
    "I": [9, 21, 33, 45],
    "J": [10, 22, 34, 46],
    "K": [11, 23, 35, 47],
    "L": [12, 24, 36, 48]
}
animal_labels = {
    "A": "🐴 马",
    "B": "🐍 蛇",
    "C": "🐉 龙",
    "D": "🐰 兔",
    "E": "🐯 虎",
    "F": "🐮 牛",
    "G": "🐭 鼠",
    "H": "🐷 猪",
    "I": "🐶 狗",
    "J": "🐔 鸡",
    "K": "🐵 猴",
    "L": "🐑 羊"
}
char_map = {
    "A": "马",
    "B": "蛇",
    "C": "龙",
    "D": "兔",
    "E": "虎",
    "F": "牛",
    "G": "鼠",
    "H": "猪",
    "I": "狗",
    "J": "鸡",
    "K": "猴",
    "L": "羊"
}

st.set_page_config(page_title="数字统计工具", layout="centered")

# 密码校验
if "auth_ok" not in st.session_state:
    st.session_state.auth_ok = False

if not st.session_state.auth_ok:
    st.title("验证访问")
    pwd_input = st.text_input("请输入访问密码", type="password")
    if st.button("确认"):
        if pwd_input == "256688":
            st.session_state.auth_ok = True
            st.rerun()
        else:
            st.error("密码错误")
    st.stop()

if "day_map" not in st.session_state:
    st.session_state.day_map = {i: 0 for i in range(1, 50)}
if "input_text" not in st.session_state:
    st.session_state.input_text = ""
if "log_list" not in st.session_state:
    st.session_state.log_list = []

st.markdown("<h2 style='text-align:center;'>数字统计工具</h2>", unsafe_allow_html=True)

keys_list = list(letter_codes.keys())
for row_idx in range(2):
    cols = st.columns(6)
    for col_idx in range(6):
        i = row_idx * 6 + col_idx
        k = keys_list[i]
        with cols[col_idx]:
            if st.button(animal_labels[k], use_container_width=True):
                st.session_state.input_text += char_map[k]

raw_in = st.session_state.input_text
zodiac_list = []
rev = {v: k for k, v in char_map.items()}
for ch in raw_in:
    if ch in rev:
        zodiac_list.append(ch)
tip_text = f"当前生肖：{','.join(zodiac_list)}" if zodiac_list else "当前生肖：无"
st.info(tip_text)

total = sum(st.session_state.day_map.values())
st.success(f"✅ 合计总天数：{total}")

st.subheader("天数表")
for r in range(10):
    c5 = st.columns(5)
    for c_idx in range(5):
        num = r * 5 + c_idx + 1
        if num > 49:
            break
        val = st.session_state.day_map[num]
        if val > 0:
            c5[c_idx].markdown(f":green[{num:02d} {val}天]")
        else:
            c5[c_idx].markdown(f":grey[{num:02d} {val}天]")

st.subheader("录入操作")
input_val = st.text_input("录入：", value=st.session_state.input_text)
day_add = st.text_input("本次增加天数：")
st.session_state.input_text = input_val


def get_target_list(s):
    target_list = []
    i = 0
    ok = True
    err = ""
    rev_map = {v: k for k, v in char_map.items()}
    while i < len(s):
        ch = s[i]
        if ch in rev_map:
            real_key = rev_map[ch]
            target_list.extend(letter_codes[real_key])
            i += 1
        elif ch.isdigit() and i + 1 < len(s) and s[i + 1].isdigit():
            two = s[i:i + 2]
            n = int(two)
            if not (1 <= n <= 49):
                err = f"{two} 不在 01~49 范围"
                ok = False
                break
            target_list.append(n)
            i += 2
        else:
            err = "格式不对，只能生肖 / 两位数字"
            ok = False
            break
    return target_list, ok, err


col1, col2 = st.columns(2)
with col1:
    if st.button("确认累加并保存", use_container_width=True):
        target_list, ok, err = get_target_list(input_val)
        if not ok:
            st.error(err)
        else:
            if not day_add.isdigit() or int(day_add) <= 0:
                st.error("天数必须是大于0的数字")
            else:
                add_d = int(day_add)
                for n in target_list:
                    st.session_state.day_map[n] += add_d
                t = time.strftime("%Y-%m-%d %H:%M:%S")
                log_line = f"[{t}] 录入：{input_val}，增加 {add_d} 天"
                st.session_state.log_list.append(log_line)
                with open("record.txt", "a", encoding="utf-8") as f:
                    f.write(log_line + "\n")
                st.session_state.input_text = ""
                st.rerun()
with col2:
    if st.button("清空全部", use_container_width=True):
        st.session_state.day_map = {i: 0 for i in range(1, 50)}
        st.session_state.input_text = ""
        st.session_state.log_list = []
        st.rerun()

st.subheader("操作日志")
for line in reversed(st.session_state.log_list[-10:]):
    st.write(line)