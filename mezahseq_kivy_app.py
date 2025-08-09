# Mezahseq_kivy_app.py
# Version Android avec Kivy
# Lit les paramètres i, j, r, Dtmin → calcule s → génère un Excel multi-feuilles avec openpyxl

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.popup import Popup
from kivy.properties import ObjectProperty
import os

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, Border, Side
from openpyxl.chart import BarChart, Reference

KV = '''
<RootWidget>:
    orientation: 'vertical'
    padding: 12
    spacing: 12

    Label:
        text: 'Mezahseq_pro (Android)'
        font_size: '20sp'
        size_hint_y: None
        height: '40dp'

    GridLayout:
        cols: 2
        spacing: 8
        row_default_height: '40dp'
        row_force_default: True

        Label:
            text: 'i (1–10) :'
        TextInput:
            id: entry_i
            multiline: False
            input_filter: 'int'

        Label:
            text: 'j (1–30) :'
        TextInput:
            id: entry_j
            multiline: False
            input_filter: 'int'

        Label:
            text: 'r :'
        TextInput:
            id: entry_r
            multiline: False

        Label:
            text: 'Dtmin :'
        TextInput:
            id: entry_dtmin
            multiline: False

    Button:
        text: 'Calculer et exporter'
        size_hint_y: None
        height: '48dp'
        on_release: root.on_calculate()

    Label:
        id: status_label
        text: ''
        size_hint_y: None
        height: '30dp'
'''

def find_min_s(i_max, j_max, r, D_tmin, s_max=10000):
    for s in range(s_max + 1):
        T_values = []
        for i in range(1, i_max + 1):
            for j in range(1, j_max + 1):
                val = j * r + s * (i - 1)
                T_values.append(val)

        all_diffs_ok = True
        for idx_a in range(len(T_values)):
            for idx_b in range(idx_a + 1, len(T_values)):
                if abs(T_values[idx_a] - T_values[idx_b]) < D_tmin:
                    all_diffs_ok = False
                    break
            if not all_diffs_ok:
                break

        if all_diffs_ok:
            return s
    return None

def generate_table(i_max, j_max, r, s):
    table = []
    for i in range(1, i_max + 1):
        row = []
        for j in range(1, j_max + 1):
            val = j * r + s * (i - 1)
            row.append(val)
        table.append(row)
    return table

def format_header(ws, title, col_count):
    cell = ws.cell(row=1, column=1)
    cell.value = title
    cell.font = Font(bold=True, size=14)
    cell.alignment = Alignment(horizontal='center', vertical='center')
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=col_count)

def apply_style(ws):
    thin = Side(border_style="thin", color="000000")
    border = Border(top=thin, left=thin, right=thin, bottom=thin)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.border = border
            cell.alignment = Alignment(horizontal='center')

def export_to_excel(table, s, filename="tableau_T.xlsx"):
    wb = Workbook()

    # Feuille 1 : valeurs entières
    ws_values = wb.active
    ws_values.title = "Valeurs_entieres"
    col_count = len(table[0]) if table else 0

    ws_values["A1"] = "Valeur calculée de s :"
    ws_values["B1"] = s
    ws_values["A1"].font = Font(bold=True)
    ws_values["B1"].font = Font(bold=True)

    if col_count > 0:
        ws_values.merge_cells(start_row=2, start_column=1, end_row=2, end_column=col_count)
    cell = ws_values.cell(row=2, column=1)
    cell.value = "Mezahseq_pro"
    cell.font = Font(bold=True, size=14)
    cell.alignment = Alignment(horizontal='center', vertical='center')

    for row in table:
        ws_values.append([int(round(v)) for v]()_
