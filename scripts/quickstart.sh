#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="253"
SKILL_SLUG="xnk-international-sales-contract"
REPO_URL="https://github.com/vbc-official/xnk-international-sales-contract.git"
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
  printf '  - %s: %s\n' "Thông tin pháp nhân 2 bên" "Tên đầy đủ, địa chỉ đăng ký, số đăng ký kinh doanh/Tax ID, người đại diện có thẩm quyền ký."
  printf '  - %s: %s\n' "Chi tiết hàng hóa & quy cách" "Tên hàng, mã HS dự kiến, tiêu chuẩn chất lượng, số lượng, dung sai (tolerance), quy cách đóng gói."
  printf '  - %s: %s\n' "Giá cả, tiền tệ & Incoterms" "Đơn giá, tổng trị giá (bằng số và bằng chữ), đồng tiền thanh toán, điều kiện Incoterms 2020."
  printf '  - %s: %s\n' "Thanh toán & giao hàng" "Phương thức thanh toán (T/T, L/C, D/P), tiến độ giao hàng, cảng xếp/dỡ, giao hàng từng phần hay chuyển tải."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản dự thảo Sales Contract song ngữ (Anh - Việt) hoặc tiếng Anh chuẩn thương mại quốc tế."
  printf '%s\n' "2. [ ] Bảng tóm tắt các điều khoản rủi ro cần đàm phán sửa đổi (nếu rà soát hợp đồng từ đối tác)."
  printf '%s\n' "3. [ ] Danh mục chứng từ giao hàng đính kèm hợp đồng."
  printf '%s\n' "4. [ ] Checklist đối chiếu thông tin ngân hàng và thẩm quyền người ký."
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
