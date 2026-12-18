#!/usr/bin/env python3
"""Python runner and input validator for ctr-logistics-3pl-warehousing."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "117",
  "slug": "ctr-logistics-3pl-warehousing",
  "title": "Soạn thảo Hợp đồng dịch vụ vận chuyển và kho vận 3PL",
  "description": "Soạn thảo Hợp đồng dịch vụ Logistics 3PL (vận tải đường bộ/biển, lưu kho, bốc xếp, đóng gói, quản lý tồn kho), quy định chặt chẽ giới hạn trách nhiệm bồi thường hàng hóa mất mát/hư hỏng, điều kiện bảo hiểm và quyền cầm giữ hàng hóa.",
  "category": "Hợp đồng B2B & Hành chính Nghị định 30/2020",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Chủ hàng & Đơn vị 3PL",
      "detail": "Thông tin pháp nhân, địa chỉ kho bãi, giấy phép kinh doanh vận tải/PCCC kho."
    },
    {
      "field": "Đặc tính hàng hóa",
      "detail": "Loại hàng, yêu cầu bảo quản đặc biệt (nhiệt độ kho lạnh, hàng dễ vỡ, hàng nguy hiểm), giá trị hàng hóa."
    },
    {
      "field": "Phạm vi dịch vụ 3PL",
      "detail": "Vận chuyển tuyến nào, lưu kho (pallet/m2), bốc xếp, dán tem, kiểm kê định kỳ, giao hàng thu hộ COD (nếu có)."
    },
    {
      "field": "Bảng giá & Phụ phí",
      "detail": "Cước vận chuyển, phí lưu kho, phí bốc xếp, phí chờ xe (demurrage), phụ phí nhiên liệu."
    },
    {
      "field": "Mức bồi thường & Bảo hiểm",
      "detail": "Mức bồi thường hàng mất/hỏng (100% giá trị hóa đơn hay theo giới hạn NĐ 163), trách nhiệm mua bảo hiểm hàng hóa."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định phạm vi dịch vụ 3PL và Tiêu chuẩn kho bãi/phương tiện",
      "actions": [
        "Liệt kê rõ các dịch vụ: nhận hàng, kiểm đếm ngoại quan, nhập kho, quản lý WMS, xuất kho, vận chuyển và đối soát chứng từ POD.",
        "Yêu cầu Đơn vị 3PL cam kết kho đạt chuẩn PCCC, chống ẩm mốc, côn trùng và duy trì nhiệt độ (nếu là kho mát/kho lạnh)."
      ]
    },
    {
      "stepTitle": "Quy định Thủ tục giao nhận, Kiểm kê và Thời điểm chuyển rủi ro",
      "actions": [
        "Rủi ro đối với hàng hóa chuyển sang Đơn vị 3PL từ thời điểm ký Biên bản bàn giao/Vận đơn nhập kho đến khi giao thành công cho người nhận (có ký nhận POD).",
        "Quy định tần suất kiểm kê tồn kho định kỳ (hàng tháng/quý) và tỷ lệ hao hụt/sai lệch cho phép (Inventory Shrinkage Allowance, thường 0% hoặc tối đa 0.1%-0.2% tùy ngành hàng)."
      ]
    },
    {
      "stepTitle": "Thiết lập Mức bồi thường mất mát, hư hỏng và Bảo hiểm hàng hóa",
      "actions": [
        "Lưu ý quy định NĐ 163/2017/NĐ-CP: Nếu không có thỏa thuận trước về giá trị hàng hóa, mức giới hạn trách nhiệm của nhà cung cấp Logistics tối đa là 500 triệu đồng/yêu cầu bồi thường (hoặc theo trọng lượng).",
        "Chủ hàng cần khai báo giá trị hàng hóa trước và thỏa thuận mức bồi thường theo giá trị hóa đơn gốc (giá vốn) hoặc yêu cầu Đơn vị 3PL mua Bảo hiểm trách nhiệm kho bãi/vận tải đầy đủ."
      ]
    },
    {
      "stepTitle": "Quy định Thời hiệu khiếu nại và Xử lý sự cố giao thông/kho bãi",
      "actions": [
        "Quy định thời hạn Chủ hàng thông báo mất mát/hư hỏng (ngay tại thời điểm nhận hàng nếu thấy bằng mắt thường, hoặc trong 03-07 ngày làm việc nếu hư hỏng bên trong).",
        "Quy trình lập Biên bản hiện trường có xác nhận của tài xế/thủ kho, chụp ảnh và giám định độc lập khi tổn thất lớn."
      ]
    },
    {
      "stepTitle": "Cài đặt Quyền cầm giữ hàng hóa (Lien) và Thanh toán cước",
      "actions": [
        "Theo Điều 239 Luật Thương mại 2005, Đơn vị 3PL có quyền cầm giữ một số lượng hàng hóa nhất định để bảo đảm thanh toán các khoản nợ cước đã đến hạn (sau khi thông báo bằng văn bản).",
        "Quy định cơ chế điều chỉnh cước vận tải khi giá dầu biến động vượt ngưỡng (ví dụ +/- 10%)."
      ]
    }
  ],
  "rules": [
    "Giới hạn trách nhiệm mặc định theo NĐ 163/2017/NĐ-CP (nếu chủ hàng không thông báo trước giá trị): Tối đa 500.000.000 VNĐ cho mỗi yêu cầu bồi thường, hoặc 2 SDR/kg (hoặc 666.67 SDR/kiện) tùy phương thức vận tải.",
    "Thời hiệu khiếu nại dịch vụ Logistics (Điều 237 LTM 2005): Nếu không nhận được thông báo khiếu nại trong vòng 14 ngày kể từ ngày giao hàng, thương nhân kinh doanh dịch vụ logistics được miễn trách nhiệm (trừ khi có thỏa thuận khác).",
    "Phí lưu kho (Storage Fee) = Số lượng Pallet/m2 thực tế theo ngày x Đơn giá ngày (hoặc mức thuê cố định tối thiểu hàng tháng)."
  ],
  "pitfalls": [
    "Chủ hàng không khai báo giá trị hàng hóa và không sửa điều khoản giới hạn trách nhiệm trong hợp đồng mẫu của 3PL, khi cháy kho hoặc mất container chỉ được bồi thường tối đa 500 triệu hoặc tính theo số kg.",
    "Quên quy định trách nhiệm mua bảo hiểm cháy nổ kho và bảo hiểm hàng hóa vận chuyển.",
    "Không kiểm tra điều kiện PCCC của kho thuê, dẫn đến hàng hóa bị mất trắng khi xảy ra hỏa hoạn và bảo hiểm từ chối bồi thường."
  ],
  "checklist": [
    "Hợp đồng dịch vụ vận chuyển và kho vận 3PL chuẩn Luật Thương mại 2005 & NĐ 163/2017.",
    "Phụ lục Bảng giá cước, phụ phí, KPI giao hàng (OTIF) và quy trình kiểm kê tồn kho.",
    "Điều khoản khai báo giá trị hàng hóa, bảo hiểm và mức bồi thường tổn thất rõ ràng.",
    "Quy trình xử lý sự cố, lập biên bản hiện trường và thời hạn khiếu nại."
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
