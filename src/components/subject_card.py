import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div style="background:#FFFFFF; border: 2px solid #14162E; border-left: 8px solid #EC4899; padding:22px; border-radius: 20px; box-shadow: 5px 5px 0px #14162E; margin-bottom:16px;">
        <h3 style="margin:0; color: #14162E; font-size: 1.45rem; font-weight: 700;">{name}</h3>
        <p style="color:#475569; margin:10px 0 14px 0; font-size:0.98rem;">
            Code : <span style="background:#EEF2FF; color:#4338CA; border:1.5px solid #C7D2FE; padding:3px 10px; border-radius:8px; font-weight:700;">{code}</span>
            &nbsp;|&nbsp; Section : <b style="color:#14162E;">{section}</b>
        </p>
    """

    if stats:
        html += """
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
        """
        for icon, label, value in stats:
            html += (
                f'<div style="background:#F0FDFA; color:#0F766E; border:1.5px solid #99F6E4; '
                f'padding:5px 12px; border-radius:999px; font-size:0.88rem; font-weight:600;">'
                f'{icon} <b>{value}</b> {label}</div>'
            )

        html += "</div>"

    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)
    if footer_callback:
        footer_callback()
