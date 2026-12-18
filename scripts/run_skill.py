#!/usr/bin/env python3
"""Python runner and input validator for ctr-force-majeure-hardship-notice."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "123",
  "slug": "ctr-force-majeure-hardship-notice",
  "title": "Soạn Thông báo sự kiện bất khả kháng và yêu cầu đàm phán lại hợp đồng",
  "description": "Soạn thảo Thông báo chính thức về Sự kiện bất khả kháng (Force Majeure) để xin miễn trách nhiệm/gia hạn tiến độ theo BLDS 2015 & Luật Thương mại 2005, hoặc Yêu cầu đàm phán lại hợp đồng khi hoàn cảnh thay đổi cơ bản (Hardship - Điều 420 BLDS).",
  "category": "Hợp đồng B2B & Hành chính Nghị định 30/2020",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin Hai Bên & Hợp đồng",
      "detail": "Số hợp đồng, nghĩa vụ đang bị ảnh hưởng (giao hàng, thi công, thanh toán)."
    },
    {
      "field": "Loại sự kiện & Mô tả thực tế",
      "detail": "Sự kiện Bất khả kháng (Force Majeure) hay Hoàn cảnh thay đổi cơ bản (Hardship); ngày bắt đầu xảy ra."
    },
    {
      "field": "Tài liệu chứng minh khách quan",
      "detail": "Văn bản của cơ quan nhà nước, xác nhận của VCCI, thông báo hãng tàu/cảng, chỉ số giá thị trường."
    },
    {
      "field": "Mức độ tác động trực tiếp",
      "detail": "Giải thích mối quan hệ nhân quả giữa sự kiện và việc không thể thực hiện nghĩa vụ hợp đồng."
    },
    {
      "field": "Đề xuất giải pháp",
      "detail": "Xin gia hạn tiến độ bao nhiêu ngày, tạm hoãn thực hiện, hay đề xuất đàm phán lại đơn giá/chia sẻ chi phí."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện Bất khả kháng (3 yếu tố) hoặc Hardship (5 yếu tố)",
      "actions": [
        "Đối với Bất khả kháng (Điều 156 BLDS): Phải chứng minh đủ 3 yếu tố: (1) Xảy ra một cách khách quan; (2) Không thể lường trước được; (3) Không thể khắc phục được mặc dù đã áp dụng mọi biện pháp cần thiết.",
        "Đối với Hoàn cảnh thay đổi cơ bản (Điều 420 BLDS): Chứng minh hoàn cảnh thay đổi khách quan sau khi ký, không thể lường trước, nếu biết trước đã không ký hoặc ký với nội dung khác hẳn, việc tiếp tục thực hiện gây thiệt hại nghiêm trọng và bên bị ảnh hưởng đã nỗ lực khắc phục."
      ]
    },
    {
      "stepTitle": "Kiểm tra thời hạn thông báo bắt buộc trong Hợp đồng",
      "actions": [
        "Rà soát điều khoản Bất khả kháng trong Hợp đồng gốc (thường yêu cầu thông báo bằng văn bản trong vòng 03-07 ngày kể từ khi sự kiện xảy ra).",
        "Lưu ý Điều 295 Luật Thương mại 2005: Nếu không thông báo kịp thời, bên vi phạm có thể mất quyền miễn trách nhiệm và phải bồi thường thiệt hại do không thông báo."
      ]
    },
    {
      "stepTitle": "Soạn thảo Công văn Thông báo và Chứng minh mối quan hệ nhân quả",
      "actions": [
        "Trình bày rõ sự kiện xảy ra ngày nào, tác động trực tiếp đến khâu nào của hợp đồng (ví dụ: nhà máy bị ngập lụt, cảng đóng cửa).",
        "Liệt kê các biện pháp khắc phục hợp lý mà doanh nghiệp đã nỗ lực thực hiện nhưng vẫn không thể hoàn thành đúng hạn."
      ]
    },
    {
      "stepTitle": "Đưa ra Đề xuất cụ thể (Gia hạn / Tạm ngưng / Đàm phán lại)",
      "actions": [
        "Với Bất khả kháng: Đề nghị kéo dài thời hạn thực hiện hợp đồng tương ứng thời gian diễn ra sự kiện (theo Điều 296 LTM 2005) và miễn phạt vi phạm.",
        "Với Hardship (Điều 420 BLDS): Đề nghị tổ chức cuộc họp đàm phán lại giá/điều kiện thực hiện trong vòng 01 tháng kể từ ngày thông báo."
      ]
    },
    {
      "stepTitle": "Đính kèm chứng cứ và Lưu giữ bằng chứng gửi văn bản",
      "actions": [
        "Đính kèm xác nhận của cơ quan chức năng (UBND, VCCI, Cảng vụ, Công an PCCC) hoặc công văn chỉ đạo của Nhà nước.",
        "Gửi chuyển phát nhanh có báo phát + email chính thức và lưu lại toàn bộ chứng từ chi phí phát sinh do nỗ lực khắc phục."
      ]
    }
  ],
  "rules": [
    "Quy tắc 3 điều kiện của Bất khả kháng (Điều 156.1 BLDS): Khách quan + Không thể lường trước + Không thể khắc phục dù đã áp dụng mọi biện pháp cần thiết.",
    "Quy tắc Điều 420 BLDS (Hardship): Trong quá trình đàm phán lại (tối đa 01 tháng), các bên vẫn phải tiếp tục thực hiện nghĩa vụ của mình theo hợp đồng, trừ trường hợp có thỏa thuận khác.",
    "Lưu ý nghĩa vụ trả tiền: Theo thông lệ trọng tài và Tòa án Việt Nam, khó khăn tài chính hoặc thiếu tiền mặt thông thường KHÔNG được coi là sự kiện bất khả kháng."
  ],
  "pitfalls": [
    "Gửi thông báo quá muộn sau khi đã trễ hạn giao hàng nhiều tuần, làm mất quyền miễn trừ trách nhiệm theo Điều 295 Luật Thương mại.",
    "Viện dẫn lý do 'tăng giá nguyên liệu' hoặc 'nhà cung cấp phụ giao chậm' là Bất khả kháng mà không chứng minh được tính không thể khắc phục.",
    "Không thu thập văn bản xác nhận của cơ quan có thẩm quyền (như VCCI, cơ quan khí tượng, PCCC) làm chứng cứ khách quan."
  ],
  "checklist": [
    "Công văn Thông báo Sự kiện bất khả kháng hoặc Yêu cầu đàm phán lại (Điều 420 BLDS) chuẩn NĐ 30/2020.",
    "Phần lập luận đáp ứng đủ 3 tiêu chí Bất khả kháng (Điều 156 BLDS) hoặc 5 tiêu chí Hardship (Điều 420 BLDS).",
    "Danh mục tài liệu chứng minh khách quan cần đính kèm.",
    "Đề xuất lộ trình gia hạn/đàm phán lại và lưu ý tiếp tục thực hiện nghĩa vụ trong thời gian chờ."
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
