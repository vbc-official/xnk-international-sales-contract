#!/usr/bin/env python3
"""Python runner and input validator for xnk-international-sales-contract."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "253",
  "slug": "xnk-international-sales-contract",
  "title": "Soạn thảo Hợp đồng ngoại thương (Sales Contract) chặt chẽ pháp lý",
  "description": "Soạn thảo và rà soát Hợp đồng mua bán hàng hóa quốc tế (Sales Contract) đầy đủ các điều khoản cốt lõi theo Công ước Viên CISG 1980 và Luật Thương mại Việt Nam, bảo vệ quyền lợi thanh toán, giao hàng và giải quyết tranh chấp.",
  "category": "Xuất Nhập Khẩu, Hải quan & Logistics",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin pháp nhân 2 bên",
      "detail": "Tên đầy đủ, địa chỉ đăng ký, số đăng ký kinh doanh/Tax ID, người đại diện có thẩm quyền ký."
    },
    {
      "field": "Chi tiết hàng hóa & quy cách",
      "detail": "Tên hàng, mã HS dự kiến, tiêu chuẩn chất lượng, số lượng, dung sai (tolerance), quy cách đóng gói."
    },
    {
      "field": "Giá cả, tiền tệ & Incoterms",
      "detail": "Đơn giá, tổng trị giá (bằng số và bằng chữ), đồng tiền thanh toán, điều kiện Incoterms 2020."
    },
    {
      "field": "Thanh toán & giao hàng",
      "detail": "Phương thức thanh toán (T/T, L/C, D/P), tiến độ giao hàng, cảng xếp/dỡ, giao hàng từng phần hay chuyển tải."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra tư cách chủ thể và thẩm quyền ký kết",
      "actions": [
        "Xác minh tên công ty, địa chỉ và người ký khớp với Giấy phép kinh doanh hoặc giấy ủy quyền hợp lệ.",
        "Đảm bảo thông tin tài khoản ngân hàng thụ hưởng ghi rõ tên chủ tài khoản, số tài khoản, SWIFT Code và địa chỉ ngân hàng."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa điều khoản Hàng hóa, Số lượng và Chất lượng",
      "actions": [
        "Mô tả hàng hóa rõ ràng, tránh chung chung; quy định dung sai số lượng (+/- %) cho hàng rời hoặc hàng nông sản/nguyên liệu.",
        "Gắn tiêu chuẩn kiểm định chất lượng cụ thể (COA, ISO, SGS/Vinacontrol tại cảng xếp hoặc cảng dỡ) và thời hạn khiếu nại chất lượng."
      ]
    },
    {
      "stepTitle": "Thiết lập điều khoản Giá, Giao hàng và Incoterms 2020",
      "actions": [
        "Quy định đơn giá gắn với điều kiện Incoterms 2020 và địa điểm cụ thể.",
        "Nêu rõ thời hạn giao hàng muộn nhất (Latest Shipment Date), cho phép hay không cho phép Partial Shipment và Transshipment."
      ]
    },
    {
      "stepTitle": "Xây dựng điều khoản Thanh toán và Chứng từ",
      "actions": [
        "Quy định chi tiết tỷ lệ đặt cọc, thời điểm thanh toán phần còn lại (theo ngày B/L hay trước khi giao hàng) và bên chịu phí ngân hàng.",
        "Liệt kê chính xác bộ chứng từ bên bán phải cung cấp (Invoice, Packing List, B/L, C/O, CQ, Bảo hiểm...)."
      ]
    },
    {
      "stepTitle": "Hoàn thiện điều khoản Bất khả kháng, Phạt vi phạm và Trọng tài",
      "actions": [
        "Quy định sự kiện Bất khả kháng (Force Majeure) theo chuẩn ICC và thời hạn thông báo (thường 7-14 ngày).",
        "Chọn Luật áp dụng và Cơ quan giải quyết tranh chấp khả thi thi hành (ví dụ: Trọng tài VIAC tại Việt Nam hoặc SIAC tại Singapore thay vì tòa án nước ngoài tốn kém)."
      ]
    }
  ],
  "rules": [
    "Mọi số liệu về Tên hàng, Đơn giá, Tổng tiền, Cảng đi/đến trong Hợp đồng phải khớp 100% với Invoice và L/C sau này.",
    "Điều khoản giải quyết tranh chấp bằng Trọng tài quốc tế dễ thi hành phán quyết tại hơn 160 nước theo Công ước New York 1958 hơn là bản án Tòa án thông thường.",
    "Luôn có điều khoản bảo lưu quyền sở hữu (Retention of Title) nếu bán trả chậm hoặc T/T sau giao hàng."
  ],
  "pitfalls": [
    "Dùng Proforma Invoice (PI) sơ sài thay cho Sales Contract trong các đơn hàng giá trị lớn, thiếu điều khoản khiếu nại và trọng tài.",
    "Không quy định rõ thời hạn mở L/C hoặc thời hạn giao hàng tính từ ngày nhận cọc/nhận L/C.",
    "Chấp nhận điều khoản 'Thanh toán sau khi hàng thông quan hoặc kiểm tra đạt tại kho người mua' khiến bên bán mất hoàn toàn kiểm soát rủi ro."
  ],
  "checklist": [
    "Bản dự thảo Sales Contract song ngữ (Anh - Việt) hoặc tiếng Anh chuẩn thương mại quốc tế.",
    "Bảng tóm tắt các điều khoản rủi ro cần đàm phán sửa đổi (nếu rà soát hợp đồng từ đối tác).",
    "Danh mục chứng từ giao hàng đính kèm hợp đồng.",
    "Checklist đối chiếu thông tin ngân hàng và thẩm quyền người ký."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
