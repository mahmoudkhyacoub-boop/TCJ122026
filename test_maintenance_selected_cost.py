from pathlib import Path
import ast

source = Path(__file__).with_name("main.py").read_text(encoding="utf-8")
ast.parse(source)

ui_start = source.index("    def ui_maintenance(self):")
ui_end = source.index("    def add_maintenance(self):", ui_start)
ui = source[ui_start:ui_end]
assert 'self.m_tree.bind("<<TreeviewSelect>>", lambda _event: self.select_maintenance_record())' in ui
assert "def select_maintenance_record(self):" in ui
assert 'self.m_id_sel = int(values[-1])' in ui
assert 'SELECT internal_cost FROM maintenance WHERE id=?' in ui

update_start = source.index("    def update_m_cost(self):")
update_end = source.index("    def add_maintenance(self):", update_start)
update = source[update_start:update_end]
assert "Use the highlighted maintenance row" in update
assert 'يرجى تحديد بند الصيانة المطلوب أولاً' in update
assert 'UPDATE maintenance SET internal_cost = ? WHERE id = ?' in update
assert 'SELECT id FROM maintenance ORDER BY id DESC LIMIT 1' not in update
print("SELECTED_MAINTENANCE_COST_FLOW=PASS")
