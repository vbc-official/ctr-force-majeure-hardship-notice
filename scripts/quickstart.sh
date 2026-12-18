#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="123"
SKILL_SLUG="ctr-force-majeure-hardship-notice"
REPO_URL="https://github.com/vbc-official/ctr-force-majeure-hardship-notice.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin Hai Bên & Hợp đồng" "Số hợp đồng, nghĩa vụ đang bị ảnh hưởng (giao hàng, thi công, thanh toán)."
  printf '  - %s: %s\n' "Loại sự kiện & Mô tả thực tế" "Sự kiện Bất khả kháng (Force Majeure) hay Hoàn cảnh thay đổi cơ bản (Hardship); ngày bắt đầu xảy ra."
  printf '  - %s: %s\n' "Tài liệu chứng minh khách quan" "Văn bản của cơ quan nhà nước, xác nhận của VCCI, thông báo hãng tàu/cảng, chỉ số giá thị trường."
  printf '  - %s: %s\n' "Mức độ tác động trực tiếp" "Giải thích mối quan hệ nhân quả giữa sự kiện và việc không thể thực hiện nghĩa vụ hợp đồng."
  printf '  - %s: %s\n' "Đề xuất giải pháp" "Xin gia hạn tiến độ bao nhiêu ngày, tạm hoãn thực hiện, hay đề xuất đàm phán lại đơn giá/chia sẻ chi phí."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Công văn Thông báo Sự kiện bất khả kháng hoặc Yêu cầu đàm phán lại (Điều 420 BLDS) chuẩn NĐ 30/2020."
  printf '%s\n' "2. [ ] Phần lập luận đáp ứng đủ 3 tiêu chí Bất khả kháng (Điều 156 BLDS) hoặc 5 tiêu chí Hardship (Điều 420 BLDS)."
  printf '%s\n' "3. [ ] Danh mục tài liệu chứng minh khách quan cần đính kèm."
  printf '%s\n' "4. [ ] Đề xuất lộ trình gia hạn/đàm phán lại và lưu ý tiếp tục thực hiện nghĩa vụ trong thời gian chờ."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
