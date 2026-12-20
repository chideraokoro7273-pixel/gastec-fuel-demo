import base64
from datetime import datetime
import os
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# --- 1. PAGE CONFIG WITH LOGO.PNG FAVICON ---
icon_path = "logo.png" if os.path.exists("logo.png") else None
st.set_page_config(
    page_title="GASTEC Fuel Intelligence",
    page_icon=icon_path,
    layout="wide",
    initial_sidebar_state="expanded",
)


def get_logo_base64(path="logo.png"):
  if os.path.exists(path):
    with open(path, "rb") as f:
      return base64.b64encode(f.read()).decode()
  return None


logo_b64 = get_logo_base64("logo.png")

# --- 2. INITIALIZE STATE ---
if "initialized" not in st.session_state:
  st.session_state.initialized = True
  st.session_state.theme = "Dark"
  st.session_state.nav = "Dashboard"
  st.session_state.company = "ABC Manufacturing Ltd."
  st.session_state.monthly_purchases = 18000
  st.session_state.monthly_consumption = 12600
  st.session_state.total_expenditure = 32400000
  st.session_state.sim_node_val = "TANK-001"

  st.session_state.tanks = [
      {
          "id": "TANK-001",
          "name": "Main Underground Storage",
          "location": "Lagos Facility",
          "capacity": 10000,
          "current": 4800,
          "previous": 4800,
          "sensor_status": "Online",
      },
      {
          "id": "TANK-002",
          "name": "Reserve Generator Day Tank",
          "location": "Lagos Facility",
          "capacity": 5000,
          "current": 2150,
          "previous": 2150,
          "sensor_status": "Online",
      },
      {
          "id": "TANK-003",
          "name": "Ogun Bulk Storage",
          "location": "Ogun Facility",
          "capacity": 5000,
          "current": 1500,
          "previous": 1500,
          "sensor_status": "Online",
      },
  ]

  st.session_state.assets = [
      {
          "Asset ID": "TANK-001",
          "Class": "Storage Tank",
          "Facility": "Lagos Facility",
          "Telemetry": "Simulated Online",
          "Metric": "4,800 / 10,000 L",
      },
      {
          "Asset ID": "TANK-002",
          "Class": "Storage Tank",
          "Facility": "Lagos Facility",
          "Telemetry": "Simulated Online",
          "Metric": "2,150 / 5,000 L",
      },
      {
          "Asset ID": "TANK-003",
          "Class": "Storage Tank",
          "Facility": "Ogun Facility",
          "Telemetry": "Simulated Online",
          "Metric": "1,500 / 5,000 L",
      },
      {
          "Asset ID": "GEN-01",
          "Class": "500kVA Generator",
          "Facility": "Lagos Facility",
          "Telemetry": "Active",
          "Metric": "3,400 L / mo",
      },
      {
          "Asset ID": "GEN-02",
          "Class": "350kVA Generator",
          "Facility": "Lagos Facility",
          "Telemetry": "Standby",
          "Metric": "1,850 L / mo",
      },
      {
          "Asset ID": "GEN-03",
          "Class": "500kVA Generator",
          "Facility": "Ogun Facility",
          "Telemetry": "Active",
          "Metric": "2,730 L / mo",
      },
      {
          "Asset ID": "GEN-04",
          "Class": "250kVA Generator",
          "Facility": "Ogun Facility",
          "Telemetry": "Maintenance",
          "Metric": "1,200 L / mo",
      },
      {
          "Asset ID": "FLT-01–08",
          "Class": "8 Logistics Trucks",
          "Facility": "Lagos & Ogun",
          "Telemetry": "Active Fleet",
          "Metric": "3,420 L / mo",
      },
  ]

  st.session_state.purchase_orders = [
      {
          "PO Number": "PO-2026-088",
          "Supplier": "GASTEC Bulk Supply",
          "Destination": "TANK-001 (Lagos)",
          "Ordered (L)": 10000,
          "Metered (L)": 10000,
          "Variance (L)": 0,
          "Status": "Reconciled",
      },
      {
          "PO Number": "PO-2026-089",
          "Supplier": "GASTEC Bulk Supply",
          "Destination": "TANK-003 (Ogun)",
          "Ordered (L)": 8000,
          "Metered (L)": 7780,
          "Variance (L)": -220,
          "Status": "Hold (-₦275,000)",
      },
  ]

  st.session_state.approvals = [
      {
          "id": "REQ-401",
          "requester": "Chinedu O. · Lagos Plant Lead",
          "category": "Bulk Tank Replenishment",
          "asset": "TANK-001",
          "liters": 5000,
          "amount_ngn": 6250000,
          "status": "Pending",
      },
      {
          "id": "REQ-402",
          "requester": "Amina B. · Fleet Supervisor",
          "category": "Highway Haulage Fuel Allocation",
          "asset": "FLT-01–08",
          "liters": 1200,
          "amount_ngn": 1500000,
          "status": "Pending",
      },
      {
          "id": "REQ-403",
          "requester": "Tunde K. · Ogun Facility Mgr",
          "category": "Generator Reserve Allocation",
          "asset": "GEN-03",
          "liters": 800,
          "amount_ngn": 1000000,
          "status": "Pending",
      },
  ]

  st.session_state.alerts = []
  st.session_state.audit_logs = [
      {
          "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
          "Actor": "Telemetry Engine",
          "Module": "Tank Monitoring",
          "Event": (
              "Initial sensor handshake verified across 3 nodes (8,450 L)."
          ),
      }
  ]


def log_event(actor, module, event):
  st.session_state.audit_logs.insert(
      0,
      {
          "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
          "Actor": actor,
          "Module": module,
          "Event": event,
      },
  )


# --- 3. HIGH-CONTRAST THEME TOKENS ---
is_dark = st.session_state.theme == "Dark"

if is_dark:
  bg_canvas = """
        radial-gradient(circle at 88% 14%, rgba(16, 185, 129, 0.16) 0%, transparent 48%),
        radial-gradient(circle at 18% 88%, rgba(6, 78, 59, 0.30) 0%, transparent 52%),
        #0A0C0F
    """
  sidebar_bg = "#0E1116"
  sidebar_border = "rgba(255, 255, 255, 0.08)"
  card_bg = "rgba(22, 26, 33, 0.85)"
  card_solid = "#161A21"
  card_border = "rgba(255, 255, 255, 0.09)"
  card_shadow = "0 14px 34px rgba(0, 0, 0, 0.45)"
  text_primary = "#F8FAFC"
  text_secondary = "#CBD5E1"
  text_muted = "#94A3B8"
  tile_bg = "rgba(255, 255, 255, 0.04)"
  tile_hover = "rgba(255, 255, 255, 0.08)"
  tile_active_bg = "linear-gradient(135deg, #059669 0%, #10B981 100%)"
  tile_active_text = "#031B11"
  input_bg = "#1E232D"
  input_text = "#F8FAFC"
  sec_btn_bg = "#1E232D"
  sec_btn_text = "#F8FAFC"
  pill_bg = "rgba(255, 255, 255, 0.07)"
  plot_text = "#CBD5E1"
  plot_grid = "rgba(255, 255, 255, 0.07)"
  tint_1 = (
      "linear-gradient(135deg, rgba(16, 185, 129, 0.24) 0%, rgba(22, 26, 33,"
      " 0.90) 100%)"
  )
  tint_2 = (
      "linear-gradient(135deg, rgba(5, 150, 105, 0.22) 0%, rgba(22, 26, 33,"
      " 0.90) 100%)"
  )
  tint_3 = (
      "linear-gradient(135deg, rgba(6, 95, 70, 0.26) 0%, rgba(22, 26, 33, 0.90)"
      " 100%)"
  )
  tint_4 = (
      "linear-gradient(135deg, rgba(217, 155, 82, 0.22) 0%, rgba(22, 26, 33,"
      " 0.90) 100%)"
  )
else:
  bg_canvas = """
        radial-gradient(circle at 90% 10%, rgba(16, 185, 129, 0.12) 0%, transparent 48%),
        radial-gradient(circle at 15% 88%, rgba(5, 150, 105, 0.07) 0%, transparent 50%),
        #F1F5F9
    """
  sidebar_bg = "#FFFFFF"
  sidebar_border = "#E2E8F0"
  card_bg = "rgba(255, 255, 255, 0.94)"
  card_solid = "#FFFFFF"
  card_border = "#E2E8F0"
  card_shadow = "0 8px 24px rgba(15, 23, 42, 0.06)"
  text_primary = "#0F172A"
  text_secondary = "#334155"
  text_muted = "#64748B"
  tile_bg = "#F8FAFC"
  tile_hover = "#ECFDF5"
  tile_active_bg = "linear-gradient(135deg, #064E3B 0%, #059669 100%)"
  tile_active_text = "#FFFFFF"
  input_bg = "#F8FAFC"
  input_text = "#0F172A"
  sec_btn_bg = "#F8FAFC"
  sec_btn_text = "#0F172A"
  pill_bg = "#FFFFFF"
  plot_text = "#334155"
  plot_grid = "rgba(15, 23, 42, 0.08)"
  tint_1 = (
      "linear-gradient(135deg, rgba(16, 185, 129, 0.16) 0%, #FFFFFF 100%)"
  )
  tint_2 = (
      "linear-gradient(135deg, rgba(5, 150, 105, 0.12) 0%, #FFFFFF 100%)"
  )
  tint_3 = (
      "linear-gradient(135deg, rgba(6, 78, 59, 0.10) 0%, #FFFFFF 100%)"
  )
  tint_4 = (
      "linear-gradient(135deg, rgba(217, 155, 82, 0.14) 0%, #FFFFFF 100%)"
  )

# --- 4. COMPLETE CSS SYSTEM (PRESERVING MATERIAL SYMBOL ICONS) ---
st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

/* Apply Geist typography without overriding Streamlit's Material Symbol icon ligatures */
html, body, [data-testid="stAppViewContainer"], p, label, input, button, h1, h2, h3, h4 {{
    font-family: 'Geist', -apple-system, BlinkMacSystemFont, sans-serif !important;
    -webkit-font-smoothing: antialiased;
}}

/* Explicitly restore Material Symbols font so arrows/chevrons render as icons, never text */
[data-testid="stIconMaterial"],
span[class*="material-symbols"],
span[class*="material-icons"] {{
    font-family: 'Material Symbols Rounded', 'Material Icons', sans-serif !important;
    font-feature-settings: 'liga' 1 !important;
    -webkit-font-feature-settings: 'liga' 1 !important;
    color: {text_secondary} !important;
}}

/* Style header & sidebar collapse button cleanly */
header[data-testid="stHeader"] {{
    background: transparent !important;
}}
[data-testid="stSidebarCollapseButton"] button,
[data-testid="collapsedControl"] button {{
    background-color: {card_solid} !important;
    border: 1px solid {card_border} !important;
    border-radius: 10px !important;
    color: {text_primary} !important;
}}

#MainMenu, footer {{
    visibility: hidden;
}}

.mono {{
    font-family: 'JetBrains Mono', monospace !important;
    font-variant-numeric: tabular-nums;
}}

[data-testid="stAppViewContainer"] {{
    background: {bg_canvas} !important;
    color: {text_primary} !important;
}}

/* Global Text Color Enforcement for Light & Dark */
.stMarkdown, .stMarkdown p, .stCaption, [data-testid="stCaptionContainer"] p, label {{
    color: {text_secondary} !important;
}}
h1, h2, h3, h4, strong, b {{
    color: {text_primary} !important;
}}

/* ARCHITECTURAL SPLIT-RAIL SIDEBAR */
[data-testid="stSidebar"] {{
    background-color: {sidebar_bg} !important;
    border-right: 1px solid {sidebar_border} !important;
}}
[data-testid="stSidebar"] > div:first-child {{
    padding: 1.25rem 1rem !important;
}}

/* 2-Column Segmented Tile Navigation in Sidebar */
[data-testid="stSidebar"] .grid-tile > button {{
    width: 100% !important;
    min-height: 44px !important;
    background: {tile_bg} !important;
    border: 1px solid {card_border} !important;
    border-radius: 12px !important;
    padding: 8px 10px !important;
    font-size: 12.5px !important;
    font-weight: 500 !important;
    color: {text_secondary} !important;
    box-shadow: none !important;
    transition: all 0.16s ease !important;
}}
[data-testid="stSidebar"] .grid-tile > button p {{
    color: {text_secondary} !important;
    font-size: 12.5px !important;
    font-weight: 500 !important;
}}
[data-testid="stSidebar"] .grid-tile > button:hover {{
    background: {tile_hover} !important;
    border-color: #10B981 !important;
}}
[data-testid="stSidebar"] .grid-tile > button:hover p {{
    color: {text_primary} !important;
}}

[data-testid="stSidebar"] .grid-tile-active > button {{
    width: 100% !important;
    min-height: 44px !important;
    background: {tile_active_bg} !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 8px 10px !important;
    box-shadow: 0 6px 16px rgba(16, 185, 129, 0.25) !important;
}}
[data-testid="stSidebar"] .grid-tile-active > button p {{
    color: {tile_active_text} !important;
    font-size: 12.5px !important;
    font-weight: 600 !important;
}}

/* All Inputs, Selectboxes, Dropdowns & Expanders (Light & Dark Safe) */
[data-baseweb="select"] > div,
[data-baseweb="input"] > div,
input[type="number"],
input[type="text"] {{
    background-color: {input_bg} !important;
    color: {input_text} !important;
    border: 1px solid {card_border} !important;
    border-radius: 11px !important;
}}
[data-baseweb="select"] span:not([class*="material"]),
[data-baseweb="select"] div {{
    color: {input_text} !important;
}}
[data-baseweb="select"] svg,
[data-testid="stNumberInput"] svg,
[data-testid="stExpander"] svg {{
    fill: {text_secondary} !important;
    color: {text_secondary} !important;
}}
ul[role="listbox"] {{
    background-color: {card_solid} !important;
    border: 1px solid {card_border} !important;
}}
ul[role="listbox"] li {{
    color: {text_primary} !important;
}}

/* Expander Fix */
[data-testid="stExpander"] {{
    background-color: {card_solid} !important;
    border: 1px solid {card_border} !important;
    border-radius: 16px !important;
}}
[data-testid="stExpander"] summary p {{
    color: {text_primary} !important;
    font-weight: 600 !important;
}}

/* Dataframes & Tables Fix */
[data-testid="stDataFrame"] {{
    background-color: {card_solid} !important;
    border-radius: 14px !important;
    border: 1px solid {card_border} !important;
}}

/* Frosted Glass Cards */
.glass-card {{
    background: {card_bg};
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid {card_border};
    border-radius: 20px;
    padding: 20px 22px;
    box-shadow: {card_shadow};
}}

[data-testid="stVerticalBlockBorderWrapper"] {{
    background: {card_bg} !important;
    backdrop-filter: blur(20px) !important;
    -webkit-backdrop-filter: blur(20px) !important;
    border: 1px solid {card_border} !important;
    border-radius: 20px !important;
    box-shadow: {card_shadow} !important;
}}

/* Top-bar utility pills */
.top-pill {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: {pill_bg};
    border: 1px solid {card_border};
    border-radius: 999px;
    padding: 7px 14px;
    font-size: 12.5px;
    font-weight: 500;
    color: {text_secondary} !important;
}}
.dot-live {{
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #10B981;
    box-shadow: 0 0 8px #10B981;
    display: inline-block;
}}

/* SUN ON LEFT EDGE — MOON ON RIGHT EDGE SLIDING TOGGLE */
.sun-moon-toggle > button {{
    background: {'#1E232D' if is_dark else '#E2E8F0'} !important;
    border: 1px solid {card_border} !important;
    border-radius: 999px !important;
    width: 82px !important;
    height: 36px !important;
    padding: 0 !important;
    position: relative !important;
    box-shadow: inset 0 1px 4px rgba(0,0,0,0.22) !important;
    overflow: hidden !important;
}}
.sun-moon-toggle > button p {{
    display: none !important;
}}
.sun-moon-toggle > button::before {{
    content: "☀          ☾";
    white-space: pre;
    position: absolute;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 11px;
    font-size: 14px;
    color: {'#94A3B8' if is_dark else '#475569'};
    z-index: 1;
}}
.sun-moon-toggle > button::after {{
    content: "{'☾' if is_dark else '☀'}";
    position: absolute;
    top: 3px;
    left: {'49px' if is_dark else '3px'};
    width: 28px;
    height: 28px;
    border-radius: 50%;
    background: {'#10B981' if is_dark else '#FFFFFF'};
    color: {'#031B11' if is_dark else '#D97706'};
    font-size: 14px;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 2px 8px rgba(0,0,0,0.3);
    z-index: 2;
    transition: left 0.25s cubic-bezier(0.34, 1.56, 0.64, 1);
}}

/* Secondary & Download Buttons */
.stButton > button[kind="secondary"],
[data-testid="stDownloadButton"] > button {{
    background-color: {sec_btn_bg} !important;
    color: {sec_btn_text} !important;
    border: 1px solid {card_border} !important;
    border-radius: 12px !important;
    font-weight: 500 !important;
}}
.stButton > button[kind="secondary"] p,
[data-testid="stDownloadButton"] > button p {{
    color: {sec_btn_text} !important;
}}
.stButton > button[kind="secondary"]:hover {{
    border-color: #10B981 !important;
}}

/* Primary Emerald Buttons */
.stButton > button[kind="primary"] {{
    background: linear-gradient(135deg, #059669 0%, #10B981 100%) !important;
    color: #031B11 !important;
    font-weight: 600 !important;
    border: none !important;
    border-radius: 12px !important;
    box-shadow: 0 4px 14px rgba(16, 185, 129, 0.28) !important;
}}
.stButton > button[kind="primary"] p {{
    color: #031B11 !important;
    font-weight: 600 !important;
}}
</style>
""",
    unsafe_allow_html=True,
)

# --- 5. ARCHITECTURAL SPLIT-RAIL SIDEBAR ---
with st.sidebar:
  if logo_b64:
    st.markdown(
        f"""
        <div style="display:flex; align-items:center; gap:14px; padding:4px 4px 18px 4px; border-bottom:1px solid {sidebar_border}; margin-bottom:16px;">
            <div style="width:58px; height:58px; border-radius:16px; background:rgba(16,185,129,0.12); border:1px solid rgba(16,185,129,0.3); display:flex; align-items:center; justify-content:center; padding:6px; flex-shrink:0;">
                <img src="data:image/png;base64,{logo_b64}" style="width:100%; height:100%; object-fit:contain; border-radius:10px;">
            </div>
            <div>
                <div style="font-weight:700; font-size:20px; letter-spacing:-0.5px; color:{text_primary}; line-height:1.1;">GASTEC</div>
                <div style="font-size:12px; color:#10B981; font-weight:600; margin-top:3px;">Fuel Intelligence</div>
                <div style="font-size:10.5px; color:{text_muted}; margin-top:1px;">Enterprise OS v2.4</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
  else:
    st.markdown(
        f"""
        <div style="display:flex; align-items:center; gap:12px; padding:4px 4px 18px 4px; border-bottom:1px solid {sidebar_border}; margin-bottom:16px;">
            <div style="width:52px; height:52px; border-radius:15px; background:linear-gradient(135deg,#059669,#10B981); display:flex; align-items:center; justify-content:center; color:#031B11; font-weight:700; font-size:22px;">G</div>
            <div>
                <div style="font-weight:700; font-size:20px; letter-spacing:-0.5px; color:{text_primary}; line-height:1.1;">GASTEC</div>
                <div style="font-size:12px; color:#10B981; font-weight:600; margin-top:3px;">Fuel Intelligence</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

  st.markdown(
      f"<div style='font-size:10.5px; font-weight:600; letter-spacing:0.9px; text-transform:uppercase; color:{text_muted}; padding:0 2px 8px 2px;'>Modules</div>",
      unsafe_allow_html=True,
  )

  open_alerts = len(
      [a for a in st.session_state.alerts if a["status"] != "Resolved"]
  )
  pending_count = len(
      [r for r in st.session_state.approvals if r["status"] == "Pending"]
  )

  nav_pairs = [
      [("Dashboard", "Overview"), ("Tank Telemetry", "Tanks")],
      [
          ("Alerts", f"Alerts ({open_alerts})" if open_alerts > 0 else "Alerts"),
          ("Fleet & Assets", "Assets (15)"),
      ],
      [("Procurement", "Orders"), ("Analytics", "Analytics")],
      [
          (
              "Approvals",
              f"Approvals ({pending_count})"
              if pending_count > 0
              else "Approvals",
          ),
          ("Audit Trail", "Audit Log"),
      ],
  ]

  for row in nav_pairs:
    col_l, col_r = st.columns(2, gap="small")
    for idx, (key, label) in enumerate(row):
      target_col = col_l if idx == 0 else col_r
      with target_col:
        is_active = st.session_state.nav == key
        cls = "grid-tile-active" if is_active else "grid-tile"
        st.markdown(f"<div class='{cls}'>", unsafe_allow_html=True)
        if st.button(label, key=f"tile_{key}", use_container_width=True):
          st.session_state.nav = key
          st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

  st.markdown(
      f"<div style='height:1px; background:{sidebar_border}; margin:16px 0 14px 0;'></div>",
      unsafe_allow_html=True,
  )

  target_tank_id = st.session_state.get("sim_node_val", "TANK-001")
  active_tank = next(
      t for t in st.session_state.tanks if t["id"] == target_tank_id
  )
  pct_sim = int((active_tank["current"] / active_tank["capacity"]) * 100)

  st.markdown(
      f"""
    <div style="background:{tile_bg}; border:1px solid {card_border}; border-radius:16px; padding:12px 14px; margin-bottom:10px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-size:10.5px; font-weight:600; text-transform:uppercase; letter-spacing:0.8px; color:#10B981;">Sensor Simulator</span>
            <span class="mono" style="font-size:11px; color:#10B981; font-weight:600;"><span class="dot-live"></span> {pct_sim}%</span>
        </div>
        <div class="mono" style="font-size:18px; font-weight:600; color:{text_primary}; margin-top:4px;">{active_tank['current']:,} L <span style="font-size:11.5px; color:{text_muted}; font-weight:400;">/ {active_tank['capacity']:,} L</span></div>
        <div style="font-size:11px; color:{text_muted};">{active_tank['location']}</div>
    </div>
    """,
      unsafe_allow_html=True,
  )

  selected_node = st.selectbox(
      "Target Tank",
      [t["id"] for t in st.session_state.tanks],
      index=[t["id"] for t in st.session_state.tanks].index(target_tank_id),
      format_func=lambda x: (
          f"{x} ({next(t['location'] for t in st.session_state.tanks if t['id'] == x)})"
      ),
      label_visibility="collapsed",
  )
  if selected_node != target_tank_id:
    st.session_state.sim_node_val = selected_node
    st.rerun()

  custom_liters = st.number_input(
      "Volume (Liters)",
      min_value=1,
      max_value=10000,
      value=500,
      step=10,
      label_visibility="collapsed",
  )

  if st.button(
      f"Simulate Drop (-{custom_liters:,} L)",
      use_container_width=True,
      type="primary",
  ):
    if active_tank["current"] >= custom_liters:
      active_tank["previous"] = active_tank["current"]
      active_tank["current"] -= custom_liters
      alert_id = f"ALT-{len(st.session_state.alerts) + 101}"
      st.session_state.alerts.insert(
          0,
          {
              "id": alert_id,
              "tank": active_tank["id"],
              "location": active_tank["location"],
              "title": f"Unusual fuel-level drop (-{custom_liters:,} litres)",
              "details": (
                  f"Reading shifted from {active_tank['previous']:,} L to"
                  f" {active_tank['current']:,} L within a short interval."
              ),
              "status": "Open",
              "timestamp": datetime.now().strftime("%H:%M:%S"),
          },
      )
      log_event(
          "IoT Anomaly Engine",
          "Alerts & Telemetry",
          (
              f"[{alert_id}] Unusual {custom_liters:,} L drop on"
              f" {active_tank['id']} ({active_tank['previous']:,} L ->"
              f" {active_tank['current']:,} L)."
          ),
      )
      st.rerun()
    else:
      st.warning(f"Tank only has {active_tank['current']:,} L.")

  c_sim1, c_sim2 = st.columns([1.65, 1], gap="small")
  with c_sim1:
    if st.button(f"+{custom_liters:,} L Refuel", use_container_width=True):
      if active_tank["current"] + custom_liters <= active_tank["capacity"]:
        active_tank["previous"] = active_tank["current"]
        active_tank["current"] += custom_liters
        st.session_state.monthly_purchases += custom_liters
        st.session_state.total_expenditure += custom_liters * 1250
        log_event(
            "IoT Telemetry",
            "Procurement",
            (
                f"Verified refuel on {active_tank['id']}: +{custom_liters:,} L"
                f" ({active_tank['previous']:,} L ->"
                f" {active_tank['current']:,} L)."
            ),
        )
        st.rerun()
      else:
        st.warning("Exceeds capacity.")
  with c_sim2:
    if st.button("Reset", use_container_width=True):
      for key in list(st.session_state.keys()):
        del st.session_state[key]
      st.rerun()

nav_choice = st.session_state.nav

# --- 6. TOP HEADER BAR WITH SUN-ON-LEFT / MOON-ON-RIGHT TOGGLE ---
h_left, h_mid, h_right = st.columns([2.3, 2.2, 0.55])
with h_left:
  page_title = "Overview" if nav_choice == "Dashboard" else nav_choice
  st.markdown(
      f"<div style='font-size:26px; font-weight:600; letter-spacing:-0.6px; color:{text_primary}; padding-top:2px;'>{page_title}</div>",
      unsafe_allow_html=True,
  )
with h_mid:
  st.markdown(
      f"""
    <div style="display:flex; gap:10px; justify-content:flex-end; align-items:center; padding-top:4px;">
        <div class="top-pill"><span class="dot-live"></span> {st.session_state.company}</div>
        <div class="top-pill">Simulated Telemetry</div>
    </div>
    """,
      unsafe_allow_html=True,
  )
with h_right:
  st.markdown(
      "<div class='sun-moon-toggle' style='padding-top:2px; display:flex; justify-content:flex-end;'>",
      unsafe_allow_html=True,
  )
  if st.button(" ", key="theme_switch"):
    st.session_state.theme = "Light" if is_dark else "Dark"
    st.rerun()
  st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

total_stock = sum(t["current"] for t in st.session_state.tanks)

# ==============================================================================
# VIEW 1: DASHBOARD
# ==============================================================================
if nav_choice == "Dashboard":
  c1, c2, c3, c4 = st.columns(4, gap="medium")
  with c1:
    st.markdown(
        f"""
        <div class="glass-card" style="background:{tint_1};">
            <div style="font-size:12px; font-weight:500; color:{text_secondary};">Total Diesel Stock</div>
            <div class="mono" style="font-size:24px; font-weight:600; color:{text_primary}; margin:8px 0 6px 0;">{total_stock:,} L</div>
            <div style="display:flex; justify-content:space-between; font-size:11.5px; color:{text_secondary};">
                <span>3 Active Tanks</span>
                <span class="mono" style="color:#10B981; font-weight:600;">{int((total_stock/20000)*100)}% Cap</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
  with c2:
    st.markdown(
        f"""
        <div class="glass-card" style="background:{tint_2};">
            <div style="font-size:12px; font-weight:500; color:{text_secondary};">Monthly Purchases</div>
            <div class="mono" style="font-size:24px; font-weight:600; color:{text_primary}; margin:8px 0 6px 0;">{st.session_state.monthly_purchases:,} L</div>
            <div style="display:flex; justify-content:space-between; font-size:11.5px; color:{text_secondary};">
                <span>GASTEC Supply</span>
                <span class="mono" style="color:#10B981; font-weight:600;">+12.4%</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
  with c3:
    st.markdown(
        f"""
        <div class="glass-card" style="background:{tint_3};">
            <div style="font-size:12px; font-weight:500; color:{text_secondary};">Monthly Consumption</div>
            <div class="mono" style="font-size:24px; font-weight:600; color:{text_primary}; margin:8px 0 6px 0;">{st.session_state.monthly_consumption:,} L</div>
            <div style="display:flex; justify-content:space-between; font-size:11.5px; color:{text_secondary};">
                <span>15 Monitored Assets</span>
                <span class="mono" style="color:#10B981; font-weight:600;">Optimal</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
  with c4:
    alert_color = "#EF4444" if open_alerts > 0 else "#10B981"
    alert_text = f"{open_alerts} Alert" if open_alerts > 0 else "0 Alerts"
    st.markdown(
        f"""
        <div class="glass-card" style="background:{tint_4};">
            <div style="font-size:12px; font-weight:500; color:{text_secondary};">Total Expenditure</div>
            <div class="mono" style="font-size:24px; font-weight:600; color:{text_primary}; margin:8px 0 6px 0;">₦{st.session_state.total_expenditure / 1_000_000:.2f}M</div>
            <div style="display:flex; justify-content:space-between; font-size:11.5px; color:{text_secondary};">
                <span>{pending_count} Pending Approvals</span>
                <span class="mono" style="color:{alert_color}; font-weight:600;">{alert_text}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

  st.markdown("<div style='height:16px;'></div>", unsafe_allow_html=True)

  with st.container(border=True):
    m_left, m_mid, m_right = st.columns([1.2, 2.2, 1.1], gap="large")
    with m_left:
      st.markdown(
          f"""
            <div style="padding: 8px 4px;">
                <div style="font-size:12px; color:{text_secondary}; font-weight:500;">Verified Net Reserve</div>
                <div class="mono" style="font-size:38px; font-weight:600; letter-spacing:-1px; color:{text_primary}; margin:6px 0;">{total_stock:,}<span style="font-size:16px; color:{text_secondary}; font-weight:400;"> L</span></div>
                <div style="font-size:12.5px; color:{text_secondary}; line-height:1.5; margin-top:10px;">
                    Automated reconciliation across Lagos & Ogun facilities. <span style="color:#10B981; font-weight:600;">99.4%</span> variance accuracy.
                </div>
            </div>
            """,
          unsafe_allow_html=True,
      )
    with m_mid:
      days = ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9", "D10"]
      fig_mid = go.Figure(
          data=[
              go.Bar(
                  name="Intake",
                  x=days,
                  y=[1200, 800, 1800, 950, 1400, 1100, 2100, 900, 1500, 1300],
                  marker_color="#10B981",
                  marker_line_width=0,
              ),
              go.Bar(
                  name="Burn",
                  x=days,
                  y=[750, 920, 840, 1100, 890, 980, 1050, 870, 940, 810],
                  marker_color="#D99B52" if is_dark else "#064E3B",
                  marker_line_width=0,
              ),
          ]
      )
      fig_mid.update_layout(
          barmode="group",
          bargap=0.32,
          height=185,
          margin=dict(l=0, r=0, t=10, b=0),
          paper_bgcolor="rgba(0,0,0,0)",
          plot_bgcolor="rgba(0,0,0,0)",
          showlegend=False,
          xaxis=dict(showgrid=False, color=plot_text, tickfont=dict(size=11)),
          yaxis=dict(
              showgrid=True,
              gridcolor=plot_grid,
              color=plot_text,
              tickfont=dict(size=10),
          ),
      )
      st.plotly_chart(fig_mid, use_container_width=True)
    with m_right:
      st.markdown(
          f"""
            <div style="padding: 8px 4px;">
                <div style="font-size:12px; color:{text_secondary}; margin-bottom:12px;">Facility Allocation</div>
                <div style="display:flex; justify-content:space-between; margin-bottom:10px; font-size:13px;">
                    <span style="color:{text_secondary};"><span style="color:#10B981;">●</span> Lagos Hub</span>
                    <span class="mono" style="font-weight:600; color:{text_primary};">7,350 L</span>
                </div>
                <div style="display:flex; justify-content:space-between; margin-bottom:10px; font-size:13px;">
                    <span style="color:{text_secondary};"><span style="color:#34D399;">●</span> Ogun Plant</span>
                    <span class="mono" style="font-weight:600; color:{text_primary};">5,250 L</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:13px;">
                    <span style="color:{text_secondary};"><span style="color:#D99B52;">●</span> Fleet Transit</span>
                    <span class="mono" style="font-weight:600; color:{text_primary};">3,420 L</span>
                </div>
            </div>
            """,
          unsafe_allow_html=True,
      )

  st.markdown("<div style='height:16px;'></div>", unsafe_allow_html=True)

  b_left, b_right = st.columns([1.35, 1], gap="medium")
  with b_left:
    with st.container(border=True):
      st.markdown(
          f"<div style='font-size:14px; font-weight:600; color:{text_primary}; margin-bottom:2px;'>Asset Burn Velocity</div>"
          f"<div style='font-size:12px; color:{text_secondary}; margin-bottom:8px;'>Monthly consumption by generator & fleet unit (Liters)</div>",
          unsafe_allow_html=True,
      )
      assets_x = ["GEN-01", "GEN-02", "GEN-03", "GEN-04", "FLEET"]
      assets_y = [3400, 1850, 2730, 1200, 3420]
      fig_bot_l = go.Figure(
          data=[
              go.Bar(
                  x=assets_x,
                  y=assets_y,
                  width=0.35,
                  marker=dict(
                      color=[
                          "#10B981",
                          "#059669",
                          "#34D399",
                          "#065F46",
                          "#D99B52" if is_dark else "#047857",
                      ],
                      cornerradius=10,
                  ),
              )
          ]
      )
      fig_bot_l.update_layout(
          height=210,
          margin=dict(l=0, r=0, t=8, b=0),
          paper_bgcolor="rgba(0,0,0,0)",
          plot_bgcolor="rgba(0,0,0,0)",
          xaxis=dict(showgrid=False, color=plot_text),
          yaxis=dict(showgrid=True, gridcolor=plot_grid, color=plot_text),
      )
      st.plotly_chart(fig_bot_l, use_container_width=True)

  with b_right:
    with st.container(border=True):
      st.markdown(
          f"<div style='font-size:14px; font-weight:600; color:{text_primary}; margin-bottom:2px;'>Live Tank Reserve Curve</div>"
          f"<div style='font-size:12px; color:{text_secondary}; margin-bottom:8px;'>24-hour telemetry trend across primary nodes</div>",
          unsafe_allow_html=True,
      )
      hrs = ["00:00", "04:00", "08:00", "12:00", "16:00", "20:00", "Now"]
      curve_vals = [9200, 9050, 8800, 9600, 9100, 8750, total_stock]
      fig_bot_r = go.Figure(
          data=[
              go.Scatter(
                  x=hrs,
                  y=curve_vals,
                  mode="lines+markers",
                  line=dict(color="#10B981", width=3, shape="spline"),
                  marker=dict(size=6, color="#34D399"),
                  fill="tozeroy",
                  fillcolor="rgba(16, 185, 129, 0.12)",
              )
          ]
      )
      fig_bot_r.update_layout(
          height=210,
          margin=dict(l=0, r=0, t=8, b=0),
          paper_bgcolor="rgba(0,0,0,0)",
          plot_bgcolor="rgba(0,0,0,0)",
          xaxis=dict(showgrid=False, color=plot_text),
          yaxis=dict(showgrid=True, gridcolor=plot_grid, color=plot_text),
      )
      st.plotly_chart(fig_bot_r, use_container_width=True)

# ==============================================================================
# VIEW 2: TANK TELEMETRY
# ==============================================================================
elif nav_choice == "Tank Telemetry":
  cols = st.columns(3, gap="medium")
  for idx, tank in enumerate(st.session_state.tanks):
    pct = int((tank["current"] / tank["capacity"]) * 100)
    delta_val = tank["current"] - tank["previous"]
    with cols[idx]:
      with st.container(border=True):
        st.markdown(
            f"""
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <span class="mono" style="font-size:15px; font-weight:600; color:{text_primary};">{tank['id']}</span>
                <span style="font-size:11.5px; color:#10B981; font-weight:500;"><span class="dot-live"></span> {tank['sensor_status']}</span>
            </div>
            <div style="font-size:12.5px; color:{text_secondary}; margin:4px 0 14px 0;">{tank['name']} · {tank['location']}</div>
            <div class="mono" style="font-size:32px; font-weight:600; color:{text_primary};">{tank['current']:,} <span style="font-size:14px; color:{text_secondary};">L ({pct}%)</span></div>
            <div style="font-size:12px; color:{'#EF4444' if delta_val < 0 else '#10B981'}; margin:6px 0 14px 0;" class="mono">
                {f"{delta_val:+,} L since previous reading" if delta_val != 0 else "No variance since last ping"}
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.progress(pct / 100)
        st.markdown(
            f"<div style='font-size:12px; color:{text_muted}; margin-top:8px;'>Previous: {tank['previous']:,} L · Max Capacity: {tank['capacity']:,} L</div>",
            unsafe_allow_html=True,
        )

# ==============================================================================
# VIEW 3: ALERTS
# ==============================================================================
elif nav_choice == "Alerts":
  if not st.session_state.alerts:
    with st.container(border=True):
      st.markdown(
          f"<div style='padding:12px; color:{text_secondary}; font-size:14px;'>No active fuel anomalies detected. Enter any liter volume and click <strong style='color:{text_primary};'>Simulate Drop</strong> in the sidebar to test anomaly detection.</div>",
          unsafe_allow_html=True,
      )
  else:
    for alert in st.session_state.alerts:
      with st.container(border=True):
        c1, c2 = st.columns([3.2, 1])
        with c1:
          st.markdown(
              f"""
              <div style="font-size:15px; font-weight:600; color:#EF4444;">[{alert['id']}] {alert['title']} · <span class="mono">{alert['tank']}</span></div>
              <div style="font-size:13px; color:{text_primary}; margin:6px 0;">{alert['details']}</div>
              <div style="font-size:12px; color:{text_secondary};">{alert['location']} · Detected {alert['timestamp']} · Status: <strong>{alert['status']}</strong></div>
              """,
              unsafe_allow_html=True,
          )
        with c2:
          if alert["status"] == "Open":
            if st.button(
                "Investigate",
                key=f"inv_{alert['id']}",
                use_container_width=True,
                type="primary",
            ):
              alert["status"] = "Under Investigation"
              log_event(
                  "Operations Lead",
                  "Alert Center",
                  f"Opened investigation on {alert['id']} ({alert['tank']}).",
              )
              st.rerun()
          elif alert["status"] == "Under Investigation":
            if st.button(
                "Mark Resolved",
                key=f"res_{alert['id']}",
                use_container_width=True,
            ):
              alert["status"] = "Resolved"
              log_event(
                  "Operations Lead",
                  "Alert Center",
                  f"Resolved alert {alert['id']} ({alert['tank']}).",
              )
              st.rerun()
          else:
            st.markdown(
                f"<div style='font-size:12px; color:{text_muted}; padding-top:8px;'>Resolved</div>",
                unsafe_allow_html=True,
            )

# ==============================================================================
# VIEW 4: FLEET & ASSETS
# ==============================================================================
elif nav_choice == "Fleet & Assets":
  with st.container(border=True):
    st.markdown(
        f"<div style='font-size:15px; font-weight:600; color:{text_primary}; margin-bottom:10px;'>Monitored Infrastructure & Fleet Registry (15 Assets)</div>",
        unsafe_allow_html=True,
    )
    st.dataframe(
        pd.DataFrame(st.session_state.assets),
        use_container_width=True,
        hide_index=True,
    )

# ==============================================================================
# VIEW 5: PROCUREMENT
# ==============================================================================
elif nav_choice == "Procurement":
  with st.expander("Create New Purchase Order"):
    with st.form("new_po_form"):
      p1, p2, p3 = st.columns(3)
      supplier = p1.selectbox(
          "Supplier", ["GASTEC Bulk Supply", "GASTEC Express Depot"]
      )
      dest_tank = p2.selectbox(
          "Destination",
          ["TANK-001 (Lagos)", "TANK-002 (Lagos)", "TANK-003 (Ogun)"],
      )
      order_qty = p3.number_input(
          "Quantity (Liters)", min_value=500, value=3000, step=500
      )
      if st.form_submit_button("Submit Order", type="primary"):
        po_num = f"PO-2026-0{len(st.session_state.purchase_orders) + 90}"
        st.session_state.purchase_orders.insert(
            0,
            {
                "PO Number": po_num,
                "Supplier": supplier,
                "Destination": dest_tank,
                "Ordered (L)": order_qty,
                "Metered (L)": 0,
                "Variance (L)": 0,
                "Status": "Awaiting Delivery",
            },
        )
        log_event(
            "Procurement Officer",
            "Procurement",
            f"Issued {po_num} ({order_qty:,} L) to {dest_tank}.",
        )
        st.rerun()

  with st.container(border=True):
    st.markdown(
        f"<div style='font-size:15px; font-weight:600; color:{text_primary}; margin-bottom:10px;'>Purchase Orders & Delivery Reconciliation</div>",
        unsafe_allow_html=True,
    )
    st.dataframe(
        pd.DataFrame(st.session_state.purchase_orders),
        use_container_width=True,
        hide_index=True,
    )

# ==============================================================================
# VIEW 6: ANALYTICS
# ==============================================================================
elif nav_choice == "Analytics":
  c_a, c_b = st.columns(2, gap="medium")
  with c_a:
    with st.container(border=True):
      st.markdown(
          f"<div style='font-size:15px; font-weight:600; color:{text_primary}; margin-bottom:8px;'>Consumption by Asset (Liters)</div>",
          unsafe_allow_html=True,
      )
      fig_a = go.Figure(
          data=[
              go.Bar(
                  x=["GEN-01", "FLT-01–08", "GEN-03", "GEN-02", "GEN-04"],
                  y=[3400, 3420, 2730, 1850, 1200],
                  width=0.4,
                  marker=dict(color="#10B981", cornerradius=8),
              )
          ]
      )
      fig_a.update_layout(
          height=280,
          margin=dict(l=0, r=0, t=10, b=0),
          paper_bgcolor="rgba(0,0,0,0)",
          plot_bgcolor="rgba(0,0,0,0)",
          xaxis=dict(showgrid=False, color=plot_text),
          yaxis=dict(showgrid=True, gridcolor=plot_grid, color=plot_text),
      )
      st.plotly_chart(fig_a, use_container_width=True)

  with c_b:
    with st.container(border=True):
      st.markdown(
          f"<div style='font-size:15px; font-weight:600; color:{text_primary}; margin-bottom:8px;'>Consumption by Facility</div>",
          unsafe_allow_html=True,
      )
      fig_b = go.Figure(
          data=[
              go.Bar(
                  x=["Lagos Facility", "Ogun Facility"],
                  y=[7350, 5250],
                  width=0.35,
                  marker=dict(
                      color=["#10B981", "#059669"], cornerradius=8
                  ),
              )
          ]
      )
      fig_b.update_layout(
          height=280,
          margin=dict(l=0, r=0, t=10, b=0),
          paper_bgcolor="rgba(0,0,0,0)",
          plot_bgcolor="rgba(0,0,0,0)",
          xaxis=dict(showgrid=False, color=plot_text),
          yaxis=dict(showgrid=True, gridcolor=plot_grid, color=plot_text),
      )
      st.plotly_chart(fig_b, use_container_width=True)

# ==============================================================================
# VIEW 7: APPROVALS
# ==============================================================================
elif nav_choice == "Approvals":
  for req in st.session_state.approvals:
    with st.container(border=True):
      a1, a2, a3 = st.columns([3, 1.5, 1.4])
      with a1:
        st.markdown(
            f"""
            <div style="font-size:14.5px; font-weight:600; color:{text_primary};"><span class="mono" style="color:#10B981;">{req['id']}</span> · {req['category']}</div>
            <div style="font-size:12.5px; color:{text_secondary}; margin-top:4px;">{req['requester']} · Target: <span class="mono">{req['asset']}</span> ({req['liters']:,} L)</div>
            """,
            unsafe_allow_html=True,
        )
      with a2:
        st.markdown(
            f"<div class='mono' style='font-size:18px; font-weight:600; color:{text_primary}; padding-top:6px;'>₦{req['amount_ngn']:,}</div>",
            unsafe_allow_html=True,
        )
      with a3:
        if req["status"] == "Pending":
          b1, b2 = st.columns(2)
          if b1.button(
              "Approve",
              key=f"app_{req['id']}",
              type="primary",
              use_container_width=True,
          ):
            req["status"] = "Approved"
            st.session_state.total_expenditure += req["amount_ngn"]
            log_event(
                "Finance Director",
                "Approvals",
                f"Approved {req['id']} (₦{req['amount_ngn']:,}).",
            )
            st.rerun()
          if b2.button(
              "Decline", key=f"rej_{req['id']}", use_container_width=True
          ):
            req["status"] = "Declined"
            log_event(
                "Finance Director",
                "Approvals",
                f"Declined {req['id']} (₦{req['amount_ngn']:,}).",
            )
            st.rerun()
        else:
          st.markdown(
              f"<div style='font-size:12.5px; color:{text_muted}; padding-top:8px;'>Status: {req['status']}</div>",
              unsafe_allow_html=True,
          )

# ==============================================================================
# VIEW 8: AUDIT TRAIL
# ==============================================================================
elif nav_choice == "Audit Trail":
  with st.container(border=True):
    st.markdown(
        f"<div style='font-size:15px; font-weight:600; color:{text_primary}; margin-bottom:10px;'>Immutable Telemetry & Transaction Log</div>",
        unsafe_allow_html=True,
    )
    audit_df = pd.DataFrame(st.session_state.audit_logs)
    st.dataframe(audit_df, use_container_width=True, hide_index=True)

    csv_data = audit_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Export Compliance Audit (.CSV)",
        data=csv_data,
        file_name=f"GASTEC_Audit_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv",
    )