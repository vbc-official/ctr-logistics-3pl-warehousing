#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="117"
SKILL_SLUG="ctr-logistics-3pl-warehousing"
REPO_URL="https://github.com/vbc-official/ctr-logistics-3pl-warehousing.git"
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
  printf '  - %s: %s\n' "Chủ hàng & Đơn vị 3PL" "Thông tin pháp nhân, địa chỉ kho bãi, giấy phép kinh doanh vận tải/PCCC kho."
  printf '  - %s: %s\n' "Đặc tính hàng hóa" "Loại hàng, yêu cầu bảo quản đặc biệt (nhiệt độ kho lạnh, hàng dễ vỡ, hàng nguy hiểm), giá trị hàng hóa."
  printf '  - %s: %s\n' "Phạm vi dịch vụ 3PL" "Vận chuyển tuyến nào, lưu kho (pallet/m2), bốc xếp, dán tem, kiểm kê định kỳ, giao hàng thu hộ COD (nếu có)."
  printf '  - %s: %s\n' "Bảng giá & Phụ phí" "Cước vận chuyển, phí lưu kho, phí bốc xếp, phí chờ xe (demurrage), phụ phí nhiên liệu."
  printf '  - %s: %s\n' "Mức bồi thường & Bảo hiểm" "Mức bồi thường hàng mất/hỏng (100% giá trị hóa đơn hay theo giới hạn NĐ 163), trách nhiệm mua bảo hiểm hàng hóa."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Hợp đồng dịch vụ vận chuyển và kho vận 3PL chuẩn Luật Thương mại 2005 & NĐ 163/2017."
  printf '%s\n' "2. [ ] Phụ lục Bảng giá cước, phụ phí, KPI giao hàng (OTIF) và quy trình kiểm kê tồn kho."
  printf '%s\n' "3. [ ] Điều khoản khai báo giá trị hàng hóa, bảo hiểm và mức bồi thường tổn thất rõ ràng."
  printf '%s\n' "4. [ ] Quy trình xử lý sự cố, lập biên bản hiện trường và thời hạn khiếu nại."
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
