# ====================================================
# 👑【GSCC Leather Footwear Global Hub】(gscc-v06.py - True 3D & Sharding Master - Part 1)
# ====================================================
import streamlit as st
import streamlit.components.v1 as components
import sqlite3
import pandas as pd
import random
import base64
import os
import urllib.parse
import glob
from io import BytesIO
try:
    import tkinter as tk
    from tkinter import filedialog
    HAS_TKINTER = True
except ImportError:
    HAS_TKINTER = False

# 🎯 加載 2026 試算表高奢圖像核心引擎
try:
    import openpyxl
    from openpyxl.drawing.image import Image as OpenpyxlImage
except ImportError:
    os.system("pip install openpyxl")
    import openpyxl
    from openpyxl.drawing.image import Image as OpenpyxlImage

current_folder = os.path.dirname(os.path.abspath(__file__))
MASTER_DB = os.path.join(current_folder, "Shoe_Trade_Master.db")

st.set_page_config(page_title="GSCC", layout="wide")

# 🌟 2026 Cyber Shield: 100% hide DEPLOY & Toolbar
st.html("""
    <script>
        const observer = new MutationObserver((mutations) => {
            const selectors = [
                '.stDeployButton',
                '[data-testid="stAppDeployButton"]',
                '[data-testid="stToolbar"]',
                '[data-testid="stDecoration"]',
                '#MainMenu'
            ];
            selectors.forEach(sel => {
                const el = window.parent.document.querySelector(sel);
                if (el) { el.style.display = 'none'; el.remove(); }
            });
            const header = window.parent.document.querySelector('header');
            if (header) { header.style.background = 'transparent'; header.style.height = '0px'; }
        });
        observer.observe(window.parent.document.body, { childList: true, subtree: true });
    </script>
""")

# 👑 頂級奢華高對比度 CSS 黑科技
st.markdown("""
    <style>
        #MainMenu, footer, [data-testid="stFooter"], [data-testid="stAppDeployButton"], [data-testid="stToolbar"], .stDeployButton { 
            display: none !important; visibility: hidden !important; opacity: 0 !important; pointer-events: none !important;
        }
        header[data-testid="stHeader"] { background-color: transparent !important; height: 0px !important; }
        [data-testid="stAppViewContainer"], .main { background-color: #0E1117 !important; color: #FFFFFF !important; }
        [data-testid="stSidebar"] { background-color: #161920 !important; }
        .main .block-container { max-width: 1250px !important; margin-left: 0 !important; margin-right: auto !important; padding-top: 1.0rem !important; }
        h1, h2, h3 { font-family: 'Playfair Display', serif !important; }
        .central-33d-box { background-color: #1A1A1A !important; border: 2px solid #D4AF37 !important; border-radius: 8px !important; padding: 10px !important; text-align: center; }
        .shoe-grid-card { background-color: #FBF9F4 !important; border: 1px solid #EAE5D9 !important; padding: 10px !important; border-radius: 6px !important; text-align: center; margin-bottom: 5px; }
        .captcha-box { background: linear-gradient(45deg, #ECEFF1, #CFD8DC); padding: 5px 15px; font-weight: bold; letter-spacing: 4px; font-style: italic; color: #37474F; border-radius: 4px; border: 1px dashed #B0BEC5; font-size: 18px; display: inline-block; transform: rotate(-1deg); }

        /* 🎯 高對比度奢華文字框（香檳金標題 + 純白醒目內容） */
        .spec-box-luxury { background-color: #1E1E1E; border-left: 4px solid #D4AF37; padding: 15px; border-radius: 6px; margin-top: 8px; }
        .spec-title-gold { color: #D4AF37 !important; font-weight: bold; font-size: 14px; margin-bottom: 6px; letter-spacing: 0.5px; }
        .spec-content-white { color: #FFFFFF !important; font-size: 15px; line-height: 1.6; margin: 0; }
        .style-header-badge { background-color: #1E1E1E; padding: 6px 14px; border-radius: 6px; border-left: 4px solid #D4AF37; display: inline-block; margin-bottom: 10px; }

        /* 🎯 Sidebar 專屬防禦線 */
        [data-testid="stSidebar"] h2 { color: #FFFFFF !important; font-size: 24px !important; font-weight: bold !important; margin-top: 5px !important; text-align: center !important; display: block !important; }
        [data-testid="stSidebar"] p { color: #D4AF37 !important; font-size: 13px !important; font-weight: bold !important; letter-spacing: 1px !important; text-align: center !important; display: block !important; }
        div[data-testid="stSidebar"] button[key*="nav_admin_btn"] { 
            background-color: #B71C1C !important; color: #FFFFFF !important; border: 2px solid #D4AF37 !important; font-weight: bold !important; font-size: 14px !important; box-shadow: 0px 4px 12px rgba(183, 28, 28, 0.7) !important; 
        }
    </style>
""", unsafe_allow_html=True)


# ====================================================
# 🧠 Multi-Database Dynamics & 3D Sharding Engine
# ====================================================
def init_master_database():
    conn = sqlite3.connect(MASTER_DB)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS master_config (cfg_key TEXT PRIMARY KEY, cfg_val TEXT)")
    defaults = {
        "master_company": "GSCC International",
        "brand_name": "ELITE ROYAL LUXURY LEATHER SELECTION",
        "factory_email": "order@elite-leather-shoes.com",
        "admin_pass": "admin888",
        "about_us": "Thirty years of artisan experience in genuine leather selection. Specialized 3D last engineering for global markets.",
        "contact_us": "TEL: +886-3-555-8888 | FAX: +886-3-555-9999\\nHeadquarters: No. 88, Industrial Park, Taiwan"
    }
    for k, v in defaults.items():
        cursor.execute("INSERT OR IGNORE INTO master_config VALUES (?, ?)", (k, v))
    cursor.execute("CREATE TABLE IF NOT EXISTS master_groups (grp_name TEXT PRIMARY KEY)")
    init_grps = ["👑 Luxury Pumps", "🥿 Artisan Loafers", "季度精選 DUNE", "KG Collection"]
    cursor.execute("SELECT COUNT(*) FROM master_groups")
    if cursor.fetchone() == 0:
        for g in init_grps:
            cursor.execute("INSERT OR IGNORE INTO master_groups VALUES (?)", (g,))
    conn.commit()
    conn.close()


def get_group_db_path(grp_name):
    safe_name = "".join(c for c in grp_name if c.isalnum() or c in (' ', '_')).strip().replace(' ', '_')
    return os.path.join(current_folder, f"Group_{safe_name}.db")


def init_group_sharding_db(db_path):
    """建立分庫並自動無痛升級補齊 shoe_model_blob 3D 模型欄位"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS shoe_samples (
            style_no TEXT PRIMARY KEY,
            style_name TEXT,
            grp_name TEXT,
            description TEXT,
            img_url TEXT,
            shoe_img_blob BLOB,
            shoe_model_blob BLOB
        )
    """)
    try:
        cursor.execute("ALTER TABLE shoe_samples ADD COLUMN shoe_model_blob BLOB")
    except:
        pass
    conn.commit()
    conn.close()


def get_master_config(key):
    conn = sqlite3.connect(MASTER_DB)
    cursor = conn.cursor()
    cursor.execute("SELECT cfg_val FROM master_config WHERE cfg_key = ?", (key,))
    res = cursor.fetchone()
    conn.close()
    return res if res else ""


def get_smart_group_string(grp_name):
    db_p = get_group_db_path(grp_name)
    if not os.path.exists(db_p):
        return f"{grp_name} (0 MB / 0 / 66 Sty)"
    size_mb = round(os.path.getsize(db_p) / (1024 * 1024), 1)
    conn = sqlite3.connect(db_p)
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT COUNT(*) FROM shoe_samples")
        res_count = cursor.fetchone()
        count = int(res_count) if res_count else 0
    except:
        count = 0
    conn.close()
    avg_usage_mb = (size_mb / count) if count > 0 else 1.5
    if avg_usage_mb < 0.1: avg_usage_mb = 1.5
    rem_sty = max(0, int((100 - size_mb) / avg_usage_mb))
    return f"{grp_name} ({size_mb} MB / {count} / {rem_sty} Sty)"

def browse_local_folder_dialog():
    if not HAS_TKINTER:
        return ""
    root = tk.Tk()
    root.withdraw()
    root.wm_attributes('-topmost', 1)
    folder_selected = filedialog.askdirectory(master=root)
    root.destroy()
    return folder_selected

init_master_database()

# ====================================================
# 🎛️ Session State Initialization
# ====================================================
if "current_page" not in st.session_state: st.session_state["current_page"] = "HOME"
if "selected_shoes_cart" not in st.session_state: st.session_state["selected_shoes_cart"] = []
if "focused_style_no" not in st.session_state: st.session_state["focused_style_no"] = ""
if "vip_is_admin" not in st.session_state: st.session_state["vip_is_admin"] = False
if "show_backdoor_input" not in st.session_state: st.session_state["show_backdoor_input"] = False
if "custom_import_path" not in st.session_state: st.session_state["custom_import_path"] = ""
if "custom_3d_import_path" not in st.session_state: st.session_state["custom_3d_import_path"] = ""
if "captcha_code" not in st.session_state: st.session_state["captcha_code"] = str(random.randint(1000, 9999))
if "email_dispatched_flag" not in st.session_state: st.session_state["email_dispatched_flag"] = False
if "excel_sync_msg" not in st.session_state: st.session_state["excel_sync_msg"] = ""

if "gscc_toast" in st.session_state and st.session_state["gscc_toast"]:
    st.toast(st.session_state["gscc_toast"], icon="👑")
    st.session_state["gscc_toast"] = ""
# ====================================================
# 🏛️ Left-Side Sidebar Business Navigation Panel - Part 2
# ====================================================
COMPANY_TITLE = get_master_config("master_company")
BRAND_SUBTITLE = get_master_config("brand_name")
cart_count = len(st.session_state["selected_shoes_cart"])

with st.sidebar:
    clean_company = str(COMPANY_TITLE).replace("(", "").replace(")", "").replace("'", "").replace(",", "").strip()
    clean_subtitle = str(BRAND_SUBTITLE).replace("(", "").replace(")", "").replace("'", "").replace(",", "").strip()

    st.markdown(f"## 🏛️ {clean_company}")
    st.markdown(f"<p>✨ {clean_subtitle} ✨</p>", unsafe_allow_html=True)
    st.markdown("---")

    if st.button("🏛️ Back to Home", width="stretch", key="nav_home_btn"):
        if st.session_state["email_dispatched_flag"]:
            st.session_state["selected_shoes_cart"] = []
            st.session_state["email_dispatched_flag"] = False
            st.session_state["captcha_code"] = str(random.randint(1000, 9999))
        st.session_state["current_page"] = "HOME"
        st.rerun()

    if st.button(f"🛒 Selected ({cart_count})", width="stretch", key="nav_cart_btn"):
        st.session_state["current_page"] = "CART"
        st.rerun()

    if st.button("ℹ️ About US", width="stretch", key="nav_about_btn"):
        st.session_state["current_page"] = "ABOUT"
        st.rerun()

    if st.button("📞 Contact US", width="stretch", key="nav_contact_btn"):
        st.session_state["current_page"] = "CONTACT"
        st.rerun()

    if st.session_state["vip_is_admin"]:
        if st.button("🔒 Admin Special Dashboard", width="stretch", key="nav_admin_btn", type="primary"):
            st.session_state["current_page"] = "ADMIN"
            st.rerun()

    if st.button("❌ Log OFF", width="stretch", key="nav_logoff_btn"):
        st.session_state["selected_shoes_cart"] = []
        st.session_state["vip_is_admin"] = False
        st.session_state["show_backdoor_input"] = False
        st.session_state["email_dispatched_flag"] = False
        st.session_state["current_page"] = "HOME"
        st.session_state["gscc_toast"] = "Logged off successfully."
        st.rerun()

    st.markdown("---")
    col_lock1, col_lock2 = st.columns([0.2, 0.8])
    with col_lock1:
        if st.button("🔒", key="sidebar_backdoor_icon_trigger"):
            st.session_state["show_backdoor_input"] = not st.session_state["show_backdoor_input"]
            st.rerun()
    with col_lock2:
        if st.session_state["show_backdoor_input"] and not st.session_state["vip_is_admin"]:
            RAW_LIVE_PASSWORD = get_master_config("admin_pass")
            LIVE_ADMIN_PASSWORD = str(RAW_LIVE_PASSWORD).replace("(", "").replace(")", "").replace("'", "").replace(",", "").strip()
            input_secret_key = st.text_input(label="Admin Vault Key", type="password", placeholder="", label_visibility="collapsed", key="sidebar_backdoor_secret_gate")
            if input_secret_key.strip() == LIVE_ADMIN_PASSWORD:
                st.session_state["vip_is_admin"] = True
                st.session_state["show_backdoor_input"] = False
                st.session_state["gscc_toast"] = "Admin dashboard unlocked!"
                st.rerun()
        if st.session_state["vip_is_admin"]:
            st.caption("👑 Administrator Engaged.")

# ====================================================
# 🪐 Dimension I: GSCC Global Showroom (HOME)
# ====================================================
if st.session_state["current_page"] == "HOME":
    st.markdown("---")

    conn_m_g = sqlite3.connect(MASTER_DB)
    df_m_g = pd.read_sql_query("SELECT grp_name FROM master_groups", conn_m_g)
    conn_m_g.close()

    available_groups = [str(g).replace("(", "").replace(")", "").replace("'", "").replace(",", "").strip() for g in df_m_g['grp_name'].tolist()] if not df_m_g.empty else ["👑 Luxury Pumps"]
    selected_grp_filter = st.selectbox("📂 Shoe Group Selection", available_groups, key="main_filter_select")

    TARGET_GROUP_DB = get_group_db_path(selected_grp_filter)
    init_group_sharding_db(TARGET_GROUP_DB)

    conn_pure = sqlite3.connect(TARGET_GROUP_DB)
    cursor_pure = conn_pure.cursor()

    if not st.session_state["focused_style_no"]:
        cursor_pure.execute("SELECT style_no FROM shoe_samples LIMIT 1")
        first_row = cursor_pure.fetchone()
        if first_row: st.session_state["focused_style_no"] = first_row[0]

    cursor_pure.execute("SELECT style_no, style_name, description, shoe_img_blob, shoe_model_blob FROM shoe_samples WHERE style_no = ?", (str(st.session_state["focused_style_no"]),))
    db_res = cursor_pure.fetchone()

    if not db_res:
        cursor_pure.execute("SELECT style_no, style_name, description, shoe_img_blob, shoe_model_blob FROM shoe_samples LIMIT 1")
        db_res = cursor_pure.fetchone()

    if db_res:
        style_no_val = str(db_res[0])
        style_desc_val = str(db_res[2]) if db_res[2] else ""
        raw_blob = db_res[3]
        raw_3d_blob = db_res[4]
    else:
        style_no_val = "GSCC-01"
        style_desc_val = "Please enter customized description for this model in Admin Excel factory."
        raw_blob = None
        raw_3d_blob = None

    focused_img_src = "data:image/jpeg;base64," + base64.b64encode(bytes(raw_blob)).decode() if (raw_blob and isinstance(raw_blob, (bytes, bytearray))) else ""
    focused_3d_src = "data:model/gltf-binary;base64," + base64.b64encode(bytes(raw_3d_blob)).decode() if (raw_3d_blob and isinstance(raw_3d_blob, (bytes, bytearray))) else ""

    col_left_3d, col_right_master = st.columns([0.75, 1.25])

    with col_left_3d:
        st.markdown("### 🔮 3D Rotation Display Area")
        st.markdown(f"""
            <div class="style-header-badge">
                <span style="color:#D4AF37; font-weight:bold; font-size:14px;">Style No: </span>
                <span style="color:#FFFFFF; font-weight:bold; font-size:17px; letter-spacing:1px;">{style_no_val}</span>
            </div>
        """, unsafe_allow_html=True)

        if raw_3d_blob and isinstance(raw_3d_blob, (bytes, bytearray)) and len(bytes(raw_3d_blob)) > 100:
            b64_3d = base64.b64encode(bytes(raw_3d_blob)).decode()
            mv_local_path = os.path.join(current_folder, "model-viewer.min.js")
            with open(mv_local_path, "r", encoding="utf-8") as f_mv:
                mv_inline_js = f_mv.read()

            viewer_code = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <script type="module">{mv_inline_js}</script>
                <style>
                    body, html {{ margin: 0; padding: 0; width: 100%; height: 100%; background-color: #FBF9F4; overflow: hidden; }}
                </style>
            </head>
            <body>
                <model-viewer 
                    src="data:model/gltf-binary;base64,{b64_3d}" 
                    alt="3D Shoe" 
                    loading="eager"
                    environment-image="neutral" 
                    camera-orbit="45deg 75deg auto" 
                    auto-rotate 
                    rotation-per-second="30deg" 
                    camera-controls 
                    shadow-intensity="1.8" 
                    exposure="1.4" 
                    style="width: 356px; height: 284px; background-color: #FBF9F4; display: block;">
                </model-viewer>
                <div style="position:fixed; bottom:6px; right:10px; color:#D4AF37; font-family:sans-serif; font-size:11px; font-weight:bold; pointer-events:none;">🧊 Drag to Rotate / Scroll to Zoom</div>
            </body>
            </html>
            """
            components.html(viewer_code, width=360, height=288)

        elif focused_img_src:

            st.markdown(f'<div class="central-33d-box" style="width:360px; height:288px; display:flex; align-items:center; justify-content:center;"><img src="{focused_img_src}" style="max-width:300px; max-height:240px; object-fit:contain;"></div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="central-33d-box" style="width:360px; height:288px; display:flex; align-items:center; justify-content:center; color:#78909C; font-size:14px;">📷 No active photo or 3D model found.</div>', unsafe_allow_html=True)

    with col_right_master:
        st.markdown("### 🗂️ Order Management Switch")
        is_focused_in_cart = style_no_val in st.session_state["selected_shoes_cart"]

        master_check = st.checkbox(f"Add style [ {style_no_val} ] to cart", value=is_focused_in_cart, key=f"m_chk_{style_no_val}")
        if master_check and not is_focused_in_cart:
            st.session_state["selected_shoes_cart"].append(style_no_val)
            st.rerun()
        elif not master_check and is_focused_in_cart:
            st.session_state["selected_shoes_cart"].remove(style_no_val)
            st.rerun()

        st.markdown("---")
        display_desc = style_desc_val.strip() if style_desc_val.strip() else "Premium top-grain selected leather, handcrafted with custom precision lasts."
        st.markdown(f"""
            <div class="spec-box-luxury">
                <div class="spec-title-gold">📝 Craft & Material Specification</div>
                <p class="spec-content-white">{display_desc}</p>
            </div>
        """, unsafe_allow_html=True)

    # ====================================================
    # 🖼️ 4×5 Luxury Photo Matrix Wall (下方獨立捲動區)
    # ====================================================
    st.markdown("---")
    df_grid = pd.read_sql_query("SELECT style_no, shoe_img_blob, shoe_model_blob FROM shoe_samples WHERE grp_name = ?", conn_pure, params=(selected_grp_filter,))
    conn_pure.close()

    if df_grid.empty:
        st.info("💡 Notification: No shoe photos present in this partition. Activate hidden backdoor in sidebar to import models.")
    else:
        with st.container(height=680, border=False):
            grid_list = df_grid.to_dict(orient="records")
            chunk_size = 8
            for i in range(0, len(grid_list), chunk_size):
                row_items = grid_list[i: i + chunk_size]
                cols_matrix = st.columns(8)
                for col_idx, item in enumerate(row_items):
                    s_no = str(item['style_no'])
                    grid_blob = item.get('shoe_img_blob')
                    has_3d = bool(item.get('shoe_model_blob'))
                    grid_img_src = "data:image/jpeg;base64," + base64.b64encode(bytes(grid_blob)).decode() if (grid_blob and isinstance(grid_blob, (bytes, bytearray))) else ""
                    is_this_in_cart = s_no in st.session_state["selected_shoes_cart"]

                    with cols_matrix[col_idx]:
                        badge_3d = '<div style="position:absolute; top:4px; right:5px; background:#1A1A1A; color:#D4AF37; font-size:9px; font-weight:bold; padding:1px 5px; border-radius:3px; border:1px solid #D4AF37;">3D</div>' if has_3d else ''
                        if grid_img_src:
                            st.markdown(f'<div class="shoe-grid-card" style="position:relative; padding:2px;" title="{s_no}">{badge_3d}<img src="{grid_img_src}" style="width:100%; border-radius:3px; height:105px; object-fit:contain; background-color:#FBF9F4;"></div>', unsafe_allow_html=True)
                        else:
                            st.markdown(f'<div class="shoe-grid-card" style="position:relative; height:109px; display:flex; align-items:center; justify-content:center; background:#ECEFF1; border-radius:3px; font-size:10px; color:#78909C;" title="{s_no}">{badge_3d}📷 N/A</div>', unsafe_allow_html=True)

                        col_btn, col_chk = st.columns([2.2, 1.0])
                        with col_btn:
                            if st.button("👁️", key=f"f_btn_{s_no}", help=f"Show 3D: {s_no}", use_container_width=True):
                                st.session_state["focused_style_no"] = s_no
                                st.rerun()
                        with col_chk:
                            grid_checkbox = st.checkbox("Select", value=is_this_in_cart, key=f"g_chk_{s_no}", label_visibility="collapsed")
                            if grid_checkbox and not is_this_in_cart:
                                st.session_state["selected_shoes_cart"].append(s_no)
                                st.session_state["focused_style_no"] = s_no
                                st.rerun()
                            elif not grid_checkbox and is_this_in_cart:
                                st.session_state["selected_shoes_cart"].remove(s_no)
                                st.session_state["focused_style_no"] = s_no
                                st.rerun()

# ----------------------------------------------------
# ℹ️ Static Information Views: About US & Contact US
# ----------------------------------------------------
elif st.session_state["current_page"] == "ABOUT":
    st.markdown("### 🏛️ About Our Enterprise")
    conn_ab = sqlite3.connect(MASTER_DB)
    try:
        rows_ph = conn_ab.execute("SELECT img_blob FROM about_photos ORDER BY id ASC").fetchall()
    except Exception:
        rows_ph = []
    conn_ab.close()

    def render_photo_card(idx, caption=""):
        if idx < len(rows_ph) and rows_ph[idx][0]:
            b64 = base64.b64encode(bytes(rows_ph[idx][0])).decode()
            cap_html = f'<div style="color:#D4AF37; font-size:12px; text-align:center; margin-top:6px; font-weight:bold;">{caption}</div>' if caption else ''
            st.markdown(f"""
                <div style="background:#1A1A1A; border:1px solid #D4AF37; border-radius:8px; padding:8px; margin:12px 0; max-width:680px;">
                    <img src="data:image/jpeg;base64,{b64}" style="width:100%; height:auto; aspect-ratio:4/3; object-fit:cover; border-radius:4px; display:block;">
                    {cap_html}
                </div>
            """, unsafe_allow_html=True)

    # 1. 頂部企業標題與大廳照片 (PDF Page 1)
    st.markdown("""
        <div style="background:#1A1A1A; border-left:4px solid #D4AF37; border-radius:6px; padding:18px 22px; margin-bottom:10px;">
            <h3 style="color:#D4AF37; margin:0 0 6px 0;">DONGGUAN GLOBAL SHOE CONCEPTS CO., LTD. (GSC)</h3>
            <div style="color:#FFFFFF; font-size:16px; font-weight:bold; margin-bottom:6px;">東莞市新瑋澤鞋業設計有限公司</div>
            <div style="color:#CCCCCC; font-size:13px;">📍 NO.9 QIGU WEST STREET, CHENWE VILLAGE, HOUJIE TOWN, DONGGUAN CITY, GUANGDONG PROVINCE, CHINA</div>
        </div>
    """, unsafe_allow_html=True)
    render_photo_card(0, "GSC Corporate Reception & Headquarters | 公司接待大廳")

    # 2. 公司背景與經營團隊 (PDF Page 2-3)
    st.markdown("""
        <div style="background:#1A1A1A; border:1px solid #333; border-radius:8px; padding:22px; color:#F5F5F5; font-size:15px; line-height:1.8; margin:14px 0;">
            <h4 style="color:#D4AF37; margin-top:0;">🏢 Company Background | 公司背景</h4>
            <p><b>東莞市新瑋澤鞋業設計有限公司（GSC）成立於 2012 年，專注於高品質女鞋的開發與製造。</b><br>
            Dongguan Global Shoe Concepts Co., Ltd. (GSC) was established in 2012 and specializes in the development and manufacturing of high-quality women's footwear.</p>
            <p>• <b>合作國際品牌：</b>與 <b>United Nude、All Black</b> 及本地手工鞋品牌 <b>DOYS、HENG SHU</b> 保持直接合作，產品銷售至美國、日本、台灣及中國市場。<br>
            • <b>樣品開發中心：</b>設有完善的樣品開發中心，可依客戶需求快速開發與提供新款樣品，並建立完整的產品開發、品質管理與生產追蹤系統。</p>
            <hr style="border-color:#333;">
            <h4 style="color:#D4AF37;">👥 Leadership Team | 經營團隊</h4>
            <p>• <b>彭先生（David Peng）</b> — 1993 年至 2001 年擔任 <i>British Shoe Corp.</i> 品質保證暨供應鏈管理總監。專長：品質管理、製鞋技術開發、供應鏈管理。<br>
            • <b>高先生（Sailor Kao）</b> — 副總經理（Vice President，2012 年至今）。專長：品質管理、製鞋技術開發、供應鏈管理、生產線建置、樣品開發。</p>
        </div>
    """, unsafe_allow_html=True)

    # 3. 品質保證與 SATRA 實驗室實景 (PDF Page 4)
    st.markdown("""
        <div style="background:#1A1A1A; border:1px solid #333; border-radius:8px; padding:22px; color:#F5F5F5; font-size:15px; line-height:1.8; margin:14px 0;">
            <h4 style="color:#D4AF37; margin-top:0;">🔬 Quality Assurance & SATRA Standards | 品質保證</h4>
            <p>設有專業實驗室，測試程序依據 <b>SATRA 國際標準與測試原則</b>執行，對每張訂單的大貨材料進行日常測試與檢驗，確保所有材料符合規定標準後方可投入生產。</p>
        </div>
    """, unsafe_allow_html=True)
    render_photo_card(1, "In-House SATRA Testing Laboratory | SATRA 國際標準專業測試實驗室")

    # 4. 整鞋穿測、無釘政策與合作願景 + 樣品室實景 (PDF Page 5-6)
    st.markdown("""
        <div style="background:#1A1A1A; border:1px solid #333; border-radius:8px; padding:22px; color:#F5F5F5; font-size:15px; line-height:1.8; margin:14px 0;">
            <p>• <b>整鞋穿測與極低退貨率：</b>針對新結構及新款式進行整鞋穿測模擬，目前所有品牌產品市場退貨率 <b>低於 0.6%</b>。<br>
            • <b>塑膠量產楦與無釘政策：</b>所有量產品均採用塑膠量產楦維持尺寸一致性，並全面推行 <b>「無釘生產政策（Tack-Free Policy）」</b>。</p>
            <hr style="border-color:#333;">
            <h4 style="color:#D4AF37;">🤝 Growing Together with Our Customers | 與客戶攜手成長</h4>
            <p>作為專業女鞋製造夥伴，我們提供從開發、技術支援、品質管理到量產交付的一站式解決方案，期待與全球合作夥伴建立長期、穩定且互利共贏的合作關係。</p>
        </div>
    """, unsafe_allow_html=True)
    render_photo_card(2, "Sample Showroom & Client Consultation Room | 樣品展示與客戶洽談中心")

    # 5. 生產車間與自動化設備實景 (PDF Page 7-9)
    if len(rows_ph) > 3:
        st.markdown("<h4 style='color:#D4AF37; margin-top:18px;'>🏭 Modern Manufacturing Lines & Automated Equipment | 現代化生產線與自動化設備</h4>", unsafe_allow_html=True)
        workshop_photos = rows_ph[3:]
        for i in range(0, len(workshop_photos), 3):
            cols_w = st.columns(3)
            for idx, r_w in enumerate(workshop_photos[i: i + 3]):
                b64_w = base64.b64encode(bytes(r_w[0])).decode()
                with cols_w[idx]:
                    st.markdown(f"""
                        <div style="background:#1A1A1A; border:1px solid #D4AF37; border-radius:6px; padding:6px; margin-bottom:12px;">
                            <img src="data:image/jpeg;base64,{b64_w}" style="width:100%; height:auto; aspect-ratio:4/3; object-fit:cover; border-radius:4px; display:block;">
                        </div>
                    """, unsafe_allow_html=True)


elif st.session_state["current_page"] == "CONTACT":
    st.markdown("### 📞 Global Contact Channels")
    raw_ct = get_master_config("contact_us")
    clean_ct = str(raw_ct).replace("(", "").replace(")", "").replace("'", "").replace(",", "").replace("\\\\n", "\n").replace("\\n", "\n").strip()
    st.warning(clean_ct)
# ----------------------------------------------------
# 🛒 Isolated Global Inquiry Cart (Selected Style Master) - Part 3
# ----------------------------------------------------
elif st.session_state["current_page"] == "CART":
    st.markdown("### 🛒 Selected Style Inquiry Hub")
    col_c_left, col_c_right = st.columns([1.2, 1.0])

    with col_c_left:
        if not st.session_state["selected_shoes_cart"]:
            st.info("💡 Your inquiry cart is currently empty. Go back to Home to select premium leather models.")
        else:
            for c_no in st.session_state["selected_shoes_cart"]:
                conn_m_find = sqlite3.connect(MASTER_DB)
                df_m_grps = pd.read_sql_query("SELECT grp_name FROM master_groups", conn_m_find)
                conn_m_find.close()

                cart_img_src = ""
                for g_row in df_m_grps["grp_name"].tolist():
                    g_clean = str(g_row).replace("(", "").replace(")", "").replace("'", "").replace(",", "").strip()
                    sub_db = get_group_db_path(g_clean)
                    if os.path.exists(sub_db):
                        try:
                            conn_sub = sqlite3.connect(sub_db)
                            cursor_sub = conn_sub.cursor()
                            cursor_sub.execute("SELECT shoe_img_blob FROM shoe_samples WHERE style_no = ?", (c_no,))
                            res_sub = cursor_sub.fetchone()
                            conn_sub.close()
                            if res_sub and res_sub[0]:
                                cart_img_src = "data:image/jpeg;base64," + base64.b64encode(bytes(res_sub[0])).decode()
                                break
                        except:
                            pass

                col_box1, col_box2 = st.columns([0.4, 3.5])
                with col_box1:
                    if cart_img_src:
                        st.markdown(
                            f'<div style="background:#FBF9F4; padding:3px; border-radius:4px; text-align:center; border:1px solid #EAE5D9;"><img src="{cart_img_src}" style="max-width:100%; border-radius:4px; max-height:45px; object-fit:contain;"></div>',
                            unsafe_allow_html=True)
                    else:
                        st.markdown(
                            '<div style="background:#ECEFF1; text-align:center; padding:15px; font-size:10px; border-radius:4px; color:#90A4AE;">📷 No Image</div>',
                            unsafe_allow_html=True)
                with col_box2:
                    col_text, col_del = st.columns([2.5, 1.0])
                    with col_text:
                        st.markdown(f"""
                            <div style="background-color:#1E1E1E; padding:8px 12px; border-radius:5px; border-left:3px solid #D4AF37;">
                                <span style="color:#D4AF37; font-weight:bold; font-size:13px;">Style No: </span>
                                <span style="color:#FFFFFF; font-weight:bold; font-size:15px; letter-spacing:1px;">{c_no}</span>
                            </div>
                        """, unsafe_allow_html=True)
                    with col_del:
                        if st.button("🗑️ Remove", key=f"cart_del_{c_no}", width="stretch"):
                            st.session_state["selected_shoes_cart"].remove(c_no)
                            st.rerun()

    with col_c_right:
        st.markdown("##### ✉️ Commercial Verification & Dispatch")

        with st.form("inquiry_form_vault"):
            buyer_email = st.text_input("✍ *Enter Your Contact Email (Required) :*",
                                        placeholder="buyer@global-enterprise.com", key="cart_buyer_email")
            st.markdown("---")
            st.markdown("##### 🔐 Anti-Bot Validation Code")
            st.markdown(f'<div class="captcha-box">{st.session_state["captcha_code"]}</div>', unsafe_allow_html=True)
            input_captcha = st.text_input("Type the 4-digit code shown above to unlock mailing action:", max_chars=4,
                                          placeholder="xxxx", key="cart_input_captcha")

            m_subj = st.text_input("Subject :",
                                   value=f"GSCC Shoes Inquiry from {buyer_email if buyer_email else 'Global Buyer'}")
            m_body = st.text_area("Message Content :",
                                  placeholder="Write your sizing, quantity or custom modification requirements here...",
                                  height=220)

            form_submitted = st.form_submit_button("Verify & Lock Inquiry Parameters")

        captcha_passed = st.session_state["cart_input_captcha"].strip() == st.session_state["captcha_code"]

        if captcha_passed and buyer_email.strip():
            st.session_state["email_dispatched_flag"] = True
            st.success("✅ Verification successful! You can send via Gmail below or 1-click copy the content.")

            raw_official_box = get_master_config("factory_email")
            OFFICIAL_BOX = str(raw_official_box).replace("(", "").replace(")", "").replace("'", "").replace(",",
                                                                                                            "").strip()

            sorted_models = sorted(st.session_state["selected_shoes_cart"])
            total_styles = len(sorted_models)
            models_vertical_list = "\n".join(sorted_models)

            manifest = (
                f"Buyer Contact: {buyer_email}\n\n"
                f"Message:\n{m_body}\n\n"
                f"Selected Shoe Models (Total {total_styles} Styles)\n"
                f"{models_vertical_list}"
            )

            encoded_subject = urllib.parse.quote(m_subj)
            encoded_body = urllib.parse.quote(manifest)
            s = chr(47)
            d = "mail" + ".google" + ".com"
            gmail_base = f"https:{s}{s}{d}{s}mail{s}?view=cm&fs=1"
            gmail_web_url = f"{gmail_base}&to={OFFICIAL_BOX}&su={encoded_subject}&body={encoded_body}"
            mailto_url = f"mailto:{OFFICIAL_BOX}?subject={encoded_subject}&body={encoded_body}"

            col_mail1, col_mail2 = st.columns(2)
            with col_mail1:
                st.link_button("🌐 Open & Send via Gmail Web", url=gmail_web_url, type="primary", use_container_width=True)
            with col_mail2:
                st.link_button("✉️ Send via Default Mail App", url=mailto_url, use_container_width=True)
        else:
            st.session_state["email_dispatched_flag"] = False
            if buyer_email.strip():
                st.warning(
                    "🔒 Security Lockout: Please type the 4-digit random code inside the form and click 'Verify & Lock Inquiry Parameters'.")
# ----------------------------------------------------
# 👑 Main Dimension III: [Admin Special Dashboard] (ADMIN) - Part 4-A
# ----------------------------------------------------
elif st.session_state["current_page"] == "ADMIN":
    if not st.session_state["vip_is_admin"]:
        st.error("🔒 Authority Denied: Verification required.")
        st.session_state["current_page"] = "HOME"
        st.rerun()

    st.markdown("## 👑 Administrator Special Configuration Command Center")
    tab_text, tab_grp, tab_import = st.tabs([
        "✍️ 1. Text & Corporate Content",
        "📂 2. Pull-down Group Sharding",
        "🖼️ 17. Excel Factory, Photos & 3D Models"
    ])

    # ----------------------------------------------------
    # TAB 1: Text Copywriting & Password Management
    # ----------------------------------------------------
    with tab_text:
        with st.form("admin_text_form"):
            st.markdown("##### 📝 Global Content Adjustments")
            clean_comp = str(get_master_config("master_company")).replace("(", "").replace(")", "").replace("'",
                                                                                                            "").replace(
                ",", "").strip()
            clean_brand = str(get_master_config("brand_name")).replace("(", "").replace(")", "").replace("'",
                                                                                                         "").replace(
                ",", "").strip()
            clean_mail = str(get_master_config("factory_email")).replace("(", "").replace(")", "").replace("'",
                                                                                                           "").replace(
                ",", "").strip()
            clean_about = str(get_master_config("about_us")).replace("(", "").replace(")", "").replace("'", "").replace(
                ",", "").replace("\\\\n", "\n").replace("\\n", "\n").strip()
            clean_contact = str(get_master_config("contact_us")).replace("(", "").replace(")", "").replace("'",
                                                                                                           "").replace(
                ",", "").replace("\\\\n", "\n").replace("\\n", "\n").strip()
            clean_pass = str(get_master_config("admin_pass")).replace("(", "").replace(")", "").replace("'",
                                                                                                        "").replace(",",
                                                                                                                    "").strip()

            n_comp = st.text_input("Modify Master Company Name :", value=clean_comp)
            n_brand = st.text_input("Modify Main Logo Name (Brand Selected) :", value=clean_brand)
            n_mail = st.text_input("Modify Factory Receiving Email Mailbox :", value=clean_mail)
            n_about = st.text_area("Modify About US Section :", value=clean_about, height=110)
            n_contact = st.text_area("Modify Contact US Section :", value=clean_contact, height=110)
            st.markdown("---")
            n_pass = st.text_input("Change Administrator Gate Password :", value=clean_pass, type="password")

            if st.form_submit_button("💾 Save All Live Updates"):
                conn_s = sqlite3.connect(MASTER_DB)
                cursor_s = conn_s.cursor()
                cursor_s.execute("INSERT OR REPLACE INTO master_config VALUES ('master_company', ?)", (n_comp.strip(),))
                cursor_s.execute("INSERT OR REPLACE INTO master_config VALUES ('brand_name', ?)", (n_brand.strip(),))
                cursor_s.execute("INSERT OR REPLACE INTO master_config VALUES ('factory_email', ?)", (n_mail.strip(),))
                cursor_s.execute("INSERT OR REPLACE INTO master_config VALUES ('about_us', ?)",
                                 (n_about.strip().replace("\n", "\\n"),))
                cursor_s.execute("INSERT OR REPLACE INTO master_config VALUES ('contact_us', ?)",
                                 (n_contact.strip().replace("\n", "\\n"),))
                cursor_s.execute("INSERT OR REPLACE INTO master_config VALUES ('admin_pass', ?)", (n_pass.strip(),))
                conn_s.commit()
                conn_s.close()
                st.session_state["gscc_toast"] = "All settings updated successfully!"
                st.rerun()

    # ----------------------------------------------------
    # TAB 2: Group Sharding Management
    # ----------------------------------------------------
    with tab_grp:
        st.markdown("##### ⚙️ Group Sharding Allocations Table")
        conn_g_m = sqlite3.connect(MASTER_DB)
        df_g_m = pd.read_sql_query("SELECT grp_name FROM master_groups", conn_g_m)
        conn_g_m.close()

        calc_list = []
        for _, r_g in df_g_m.iterrows():
            g_clean = str(r_g["grp_name"]).replace("(", "").replace(")", "").replace("'", "").replace(",", "").strip()
            calc_list.append({"Active Group Database Partition": get_smart_group_string(g_clean)})

        st.dataframe(pd.DataFrame(calc_list), width="stretch")
        col_add, col_del = st.columns(2)

        with col_add:
            with st.form("add_group_form"):
                st.markdown("**➕ Provision New Group Database**")
                new_grp_input = st.text_input("Enter New Group Label :", placeholder="e.g., Casual Luxury Sneakers")
                if st.form_submit_button("Confirm New Group"):
                    if new_grp_input.strip():
                        conn_g_a = sqlite3.connect(MASTER_DB)
                        conn_g_a.execute("INSERT OR IGNORE INTO master_groups VALUES (?)", (new_grp_input.strip(),))
                        conn_g_a.commit()
                        conn_g_a.close()
                        st.session_state["gscc_toast"] = f"Group [{new_grp_input}] added!"
                        st.rerun()

        with col_del:
            with st.form("del_group_form"):
                st.markdown("**🔥 Safely Drop Group Vault**")
                grp_options = [str(g).replace("(", "").replace(")", "").replace("'", "").replace(",", "").strip() for g
                               in df_g_m["grp_name"].tolist()]
                target_del_grp = st.selectbox("Select Target Group to Drop :", options=grp_options)
                cascade_del = st.checkbox("⚠️ Cascade wipe all shoe styles, photos & 3D models in this partition",
                                          value=False)
                if st.form_submit_button("Execute Drop"):
                    if target_del_grp:
                        conn_g_d = sqlite3.connect(MASTER_DB)
                        conn_g_d.execute("DELETE FROM master_groups WHERE grp_name = ?", (target_del_grp,))
                        conn_g_d.commit()
                        conn_g_d.close()
                        if cascade_del:
                            sub_db_p = get_group_db_path(target_del_grp)
                            if os.path.exists(sub_db_p):
                                try:
                                    os.remove(sub_db_p)
                                except:
                                    pass
                        st.session_state["gscc_toast"] = f"Group [{target_del_grp}] removed."
                        st.rerun()

    # ----------------------------------------------------
    # TAB 3: Excel Factory, 2D Photos & 3D Models (.glb) Import
    # ----------------------------------------------------
    with tab_import:
        conn_g_imp = sqlite3.connect(MASTER_DB)
        df_g_imp = pd.read_sql_query("SELECT grp_name FROM master_groups", conn_g_imp)
        conn_g_imp.close()
        import_grp_options = [str(g).replace("(", "").replace(")", "").replace("'", "").replace(",", "").strip() for g
                              in df_g_imp["grp_name"].tolist()]

        target_import_grp = st.selectbox("🎯 Select Target Group Partition :", options=import_grp_options,
                                         key="admin_import_grp_select")
        TARGET_SUB_DB = get_group_db_path(target_import_grp)
        init_group_sharding_db(TARGET_SUB_DB)

        st.markdown("---")
        # 1. EXPORT EXCEL
        st.markdown("**📊 1. Export Group Matrix to Excel**")
        col_ex1, _ = st.columns([1.5, 3.5])
        with col_ex1:
            gen_excel_clicked = st.button("📤 Export Excel", key="btn_gen_xl", width="stretch")

        if gen_excel_clicked:
            conn_ex = sqlite3.connect(TARGET_SUB_DB)
            df_ex = pd.read_sql_query(
                "SELECT style_no, style_name, grp_name, description, shoe_img_blob FROM shoe_samples WHERE grp_name = ?",
                conn_ex, params=(target_import_grp,))
            conn_ex.close()

            if df_ex.empty:
                st.warning("⚠️ No models found in this group to export.")
            else:
                wb = openpyxl.Workbook()
                ws = wb.active
                ws.title = "GSCC_Matrix"
                ws.append(["Group Name", "Style No", "Style Name", "Shoe Photo", "Craft & Material Specification"])

                for col_num in range(1, 6):
                    ws.cell(row=1, column=col_num).font = openpyxl.styles.Font(bold=True, color="FFFFFF")
                    ws.cell(row=1, column=col_num).fill = openpyxl.styles.PatternFill(start_color="1A1A1A",
                                                                                      end_color="1A1A1A",
                                                                                      fill_type="solid")

                ws.column_dimensions['A'].width = 22
                ws.column_dimensions['B'].width = 18
                ws.column_dimensions['C'].width = 20
                ws.column_dimensions['D'].width = 20
                ws.column_dimensions['E'].width = 50

                for idx, row in df_ex.iterrows():
                    r_num = idx + 2
                    c_grp = str(row['grp_name']).strip()
                    c_no = str(row['style_no']).strip()
                    raw_sname = str(row['style_name']).strip() if pd.notna(row['style_name']) else ""
                    c_name = "" if raw_sname.startswith("Artisan") else raw_sname
                    c_desc = str(row['description']).strip() if pd.notna(row['description']) else ""

                    ws.cell(row=r_num, column=1, value=c_grp)
                    ws.cell(row=r_num, column=2, value=c_no)
                    ws.cell(row=r_num, column=3, value=c_name)
                    ws.cell(row=r_num, column=5, value=c_desc)
                    ws.row_dimensions[r_num].height = 60

                    blob_bytes = row['shoe_img_blob']
                    if blob_bytes and isinstance(blob_bytes, (bytes, bytearray)):
                        try:
                            img_xl = OpenpyxlImage(BytesIO(blob_bytes))
                            img_xl.width = 135
                            img_xl.height = 75
                            ws.add_image(img_xl, f"D{r_num}")
                        except:
                            pass

                excel_stream = BytesIO()
                wb.save(excel_stream)
                excel_stream.seek(0)

                col_dl1, _ = st.columns([1.5, 3.5])
                with col_dl1:
                    st.download_button(
                        label="💾 Download Excel",
                        data=excel_stream,
                        file_name=f"GSCC_{target_import_grp.replace(' ', '_')}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        width="stretch"
                    )

        st.markdown("---")
        # 2. IMPORT EXCEL (Overwrite)
        st.markdown("**📥 2. Import Specification Excel (Overwrite)**")
        if st.session_state["excel_sync_msg"]:
            st.success(st.session_state["excel_sync_msg"])
            st.session_state["excel_sync_msg"] = ""

        col_up1, _ = st.columns([2.2, 2.8])
        with col_up1:
            uploaded_xl_file = st.file_uploader("Browse Excel File (.xlsx) :", type=["xlsx"], key="xl_uploader_widget")

        if uploaded_xl_file is not None:
            col_imp_btn, _ = st.columns([1.5, 3.5])
            with col_imp_btn:
                start_xl_sync = st.button("🚀 Start Import Excel", key="btn_sync_xl", width="stretch")

            if start_xl_sync:
                try:
                    df_up_xl = pd.read_excel(uploaded_xl_file)
                    df_up_xl.columns = [str(c).strip() for c in df_up_xl.columns]
                    style_col = "Style No" if "Style No" in df_up_xl.columns else df_up_xl.columns[1]
                    name_col = "Style Name" if "Style Name" in df_up_xl.columns else None
                    desc_col = "Craft & Material Specification" if "Craft & Material Specification" in df_up_xl.columns else df_up_xl.columns[-1]

                    conn_sync = sqlite3.connect(TARGET_SUB_DB)
                    cursor_sync = conn_sync.cursor()
                    sync_count = 0

                    for _, xl_row in df_up_xl.iterrows():
                        xl_no = str(xl_row[style_col]).strip().upper()
                        xl_desc = str(xl_row[desc_col]).strip() if pd.notna(xl_row[desc_col]) else ""
                        xl_name = str(xl_row[name_col]).strip() if (name_col and pd.notna(xl_row[name_col])) else ""
                        cursor_sync.execute("UPDATE shoe_samples SET description = ?, style_name = ? WHERE style_no = ?", (xl_desc, xl_name, xl_no))
                        sync_count += 1

                    conn_sync.commit()
                    conn_sync.close()
                    st.session_state["excel_sync_msg"] = f"✅ Excel Import Complete! Updated {sync_count} styles in [{target_import_grp}]."
                    st.rerun()
                except Exception as ex_xl:
                    st.error(f"❌ Excel Import Failed: {ex_xl}")

        st.markdown("---")
        # 3. BATCH 2D PHOTO IMPORT
        st.markdown("**📂 3. Batch Auto-Blob Local Photo Import (.jpg / .png)**")
        col_brw1, col_brw2 = st.columns([1.5, 3.5])
        with col_brw1:
            if st.button("📁 Browse Folder", key="btn_browse_local_dir", width="stretch"):
                chosen_dir = browse_local_folder_dialog()
                if chosen_dir:
                    st.session_state["custom_import_path"] = chosen_dir
                    st.rerun()
        with col_brw2:
            if st.session_state["custom_import_path"]:
                st.info(f"Selected Photo Folder: `{st.session_state['custom_import_path']}`")
            else:
                st.caption("Click 'Browse Folder' to select your local shoe photo directory.")

        if st.session_state["custom_import_path"] and os.path.exists(st.session_state["custom_import_path"]):
            raw_local_images = []
            for ext in ["*.jpg", "*.JPG", "*.jpeg", "*.JPEG", "*.png", "*.PNG"]:
                raw_local_images.extend(glob.glob(os.path.join(st.session_state["custom_import_path"], ext)))
            local_images = list(set(raw_local_images))

            conn_chk = sqlite3.connect(TARGET_SUB_DB)
            existing_styles = pd.read_sql_query("SELECT style_no FROM shoe_samples", conn_chk)["style_no"].tolist()
            conn_chk.close()

            pending_items = []
            for img_path in local_images:
                f_name = os.path.basename(img_path)
                s_no_extracted = os.path.splitext(f_name)[0].strip().upper()
                if s_no_extracted not in existing_styles:
                    pending_items.append({"file_name": f_name, "style_no": s_no_extracted, "full_path": img_path})

            st.write(f"🔍 Found **{len(local_images)}** photos (**{len(pending_items)}** new styles ready to import).")

            if pending_items:
                col_pimp1, _ = st.columns([1.5, 3.5])
                with col_pimp1:
                    start_photo_imp = st.button("🚀 Start Import Photos", key="btn_execute_smart_import", width="stretch")

                if start_photo_imp:
                    conn_ins = sqlite3.connect(TARGET_SUB_DB)
                    cursor_ins = conn_ins.cursor()
                    success_count = 0

                    for item in pending_items:
                        blob_bytes = None
                        try:
                            with open(item["full_path"], "rb") as f_img:
                                blob_bytes = f_img.read()
                        except:
                            blob_bytes = None

                        cursor_ins.execute(
                            "INSERT OR IGNORE INTO shoe_samples (style_no, style_name, grp_name, description, img_url, shoe_img_blob) VALUES (?, ?, ?, ?, ?, ?)",
                            (item["style_no"], "", target_import_grp, "", "", sqlite3.Binary(blob_bytes) if blob_bytes else None)
                        )
                        success_count += 1

                    conn_ins.commit()
                    conn_ins.close()
                    st.session_state["gscc_toast"] = f"✅ Imported {success_count} new shoe photos into [{target_import_grp}]!"
                    st.rerun()
        st.markdown("---")
        # 🎯 4. BATCH 3D MODEL (.glb) IMPORT
        st.markdown("**🧊 4. Batch Auto-Blob 3D Model Import (.glb)**")
        col_3d1, col_3d2 = st.columns([1.5, 3.5])
        with col_3d1:
            if st.button("📁 Browse 3D Folder", key="btn_browse_3d_dir", width="stretch"):
                chosen_3d_dir = browse_local_folder_dialog()
                if chosen_3d_dir:
                    st.session_state["custom_3d_import_path"] = chosen_3d_dir
                    st.rerun()
        with col_3d2:
            if st.session_state["custom_3d_import_path"]:
                st.info(f"Selected 3D Folder: `{st.session_state['custom_3d_import_path']}`")
            else:
                st.caption("Click 'Browse 3D Folder' to select your .glb 3D models directory.")

        if st.session_state["custom_3d_import_path"] and os.path.exists(st.session_state["custom_3d_import_path"]):
            raw_3d_files = []
            for ext in ["*.glb", "*.GLB"]:
                raw_3d_files.extend(glob.glob(os.path.join(st.session_state["custom_3d_import_path"], ext)))
            local_3d_files = list(set(raw_3d_files))

            st.write(f"🔍 Found **{len(local_3d_files)}** 3D `.glb` models ready to sync by Style No.")

            if local_3d_files:
                col_3dimp1, _ = st.columns([1.5, 3.5])
                with col_3dimp1:
                    start_3d_imp = st.button("🚀 Start Import 3D Models", key="btn_execute_3d_import", width="stretch")

                if start_3d_imp:
                    conn_3d = sqlite3.connect(TARGET_SUB_DB)
                    cursor_3d = conn_3d.cursor()
                    sync_3d_count = 0

                    for glb_path in local_3d_files:
                        f_name = os.path.basename(glb_path)
                        s_no_3d = os.path.splitext(f_name)[0].strip().upper()
                        glb_bytes = None
                        try:
                            with open(glb_path, "rb") as f_glb:
                                glb_bytes = f_glb.read()
                        except:
                            glb_bytes = None

                        if glb_bytes:
                            cursor_3d.execute("SELECT COUNT(*) FROM shoe_samples WHERE style_no = ?", (s_no_3d,))
                            exists = cursor_3d.fetchone()[0] > 0
                            if exists:
                                cursor_3d.execute(
                                    "UPDATE shoe_samples SET shoe_model_blob = ? WHERE style_no = ?",
                                    (sqlite3.Binary(glb_bytes), s_no_3d)
                                )
                            else:
                                cursor_3d.execute(
                                    "INSERT INTO shoe_samples (style_no, style_name, grp_name, description, img_url, shoe_model_blob) VALUES (?, ?, ?, ?, ?, ?)",
                                    (s_no_3d, "", target_import_grp, "", "", sqlite3.Binary(glb_bytes))
                                )
                            sync_3d_count += 1

                    conn_3d.commit()
                    conn_3d.close()
                    st.session_state["gscc_toast"] = f"🧊 Imported & synced {sync_3d_count} 3D models into [{target_import_grp}]!"
                    st.rerun()

