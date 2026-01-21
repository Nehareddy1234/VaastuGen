#!/usr/bin/env python3
"""
VaasthuGen Demo - Run this file
python run_demo.py "3BHK 1200 sqft north"
"""

import sys
from app.core.parser import parse_requirements, pick_template
from app.core.vastu_rules import evaluate_vastu
from app.core.fixer import basic_vastu_fix
from app.core.renderer import render_plan

def main():
    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
    else:
        text = input("Enter requirements (e.g. '3BHK 1200 sqft north'): ")
    
    print(f"\n📝 Input: {text}")
    
    # Parse
    req = parse_requirements(text)
    print(f"✅ Parsed: {req}")
    
    # Generate
    plan, tmpl_area = pick_template(req)
    print(f"📐 Selected template: {req['bhk']}BHK, {tmpl_area:.0f}sqft")
    
    # Evaluate before
    before = evaluate_vastu(plan)
    print(f"🔍 Vastu BEFORE: {before['score']}/100")
    if before['violations']:
        print("   Violations:", ", ".join(before['violations']))
    
    # Fix
    plan = basic_vastu_fix(plan)
    
    # Evaluate after
    after = evaluate_vastu(plan)
    print(f"✅ Vastu AFTER: {after['score']}/100")
    if after['violations']:
        print("   Remaining:", ", ".join(after['violations']))
    
    # Render
    img_path = render_plan(plan)
    print(f"🖼️  Saved: {img_path}")
    print("\n🎉 Demo complete! Open the PNG to see the floor plan.")

if __name__ == "__main__":
    main()
