import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
