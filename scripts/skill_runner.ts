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
