---
marp: true
theme: default
paginate: true
size: 16:9
lang: vi
title: Phân tích xu hướng giá và khối lượng giao dịch XAU/USD (2004–2026)
description: Slide thuyết trình đồ án XAU/USD 15m Analysis (Bản Simplify)
style: |
  :root {
    --bg-paper: #FAF8F4;
    --bg-surface: #FFFFFF;
    --bg-tint: #F3ECDC;
    --ink-primary: #181A1F;
    --ink-muted: #4A515E;
    --gold-accent: #8F6000;
    --gold-bar: #B8860B;
    --line-subtle: #D5CCB8;
    --bull: #1B653E;
    --bear: #9E2A2F;
  }

  section {
    background-color: var(--bg-paper);
    color: var(--ink-primary);
    font-family: "Be Vietnam Pro", "Segoe UI", system-ui, -apple-system, sans-serif;
    font-size: 23px;
    line-height: 1.45;
    padding: 46px 58px 54px;
    justify-content: flex-start;
    text-align: start;
  }

  h1, h2, h3 {
    color: var(--ink-primary);
    line-height: 1.18;
    margin: 0 0 0.55rem;
    font-weight: 700;
    text-wrap: balance;
    letter-spacing: -0.015em;
  }

  h1 {
    font-size: 2.05rem;
  }

  h2 {
    font-size: 1.42rem;
    padding-bottom: 0.4rem;
    border-bottom: 2px solid var(--gold-bar);
    margin-bottom: 0.85rem;
  }

  h3 {
    font-size: 1.02rem;
    color: var(--gold-accent);
    margin-bottom: 0.35rem;
  }

  p, li {
    font-size: 0.92rem;
    line-height: 1.48;
    color: var(--ink-primary);
    text-wrap: pretty;
    margin: 0.25rem 0;
  }

  ul {
    padding-left: 1.25rem;
    margin: 0.25rem 0;
  }

  li + li {
    margin-top: 0.35rem;
  }

  code {
    font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace;
    font-size: 0.82em;
    background: var(--bg-tint);
    color: var(--ink-primary);
    padding: 0.1em 0.36em;
    border-radius: 4px;
    border: 1px solid var(--line-subtle);
  }

  strong {
    color: var(--ink-primary);
    font-weight: 700;
  }

  .accent {
    color: var(--gold-accent);
    font-weight: 700;
  }

  .muted {
    color: var(--ink-muted);
    font-size: 0.84rem;
  }

  header {
    color: var(--ink-muted);
    font-size: 0.68rem;
    font-weight: 600;
    left: 58px;
    top: 18px;
  }

  footer {
    color: var(--ink-muted);
    font-size: 0.68rem;
    left: 58px;
    bottom: 18px;
  }

  section::after {
    color: var(--gold-accent);
    font-size: 0.72rem;
    font-weight: 700;
    right: 58px;
    bottom: 18px;
  }

  /* Cover layout */
  section.cover {
    display: grid;
    grid-template-columns: 1.75fr 0.95fr;
    gap: 2.2rem;
    align-items: center;
    padding: 54px 58px;
  }

  .cover-main h1 {
    font-size: 2.15rem;
    line-height: 1.15;
    margin-bottom: 0.8rem;
  }

  .cover-sub {
    font-size: 1.02rem;
    color: var(--ink-muted);
    margin-bottom: 1.25rem;
    max-width: 54ch;
  }

  .cover-meta {
    border-top: 1px solid var(--line-subtle);
    padding-top: 0.8rem;
    font-size: 0.84rem;
    color: var(--ink-muted);
  }

  .cover-rail {
    background: var(--bg-surface);
    border: 1px solid var(--line-subtle);
    border-left: 6px solid var(--gold-bar);
    padding: 1.35rem 1.4rem;
    border-radius: 6px;
  }

  .cover-stat + .cover-stat {
    margin-top: 0.95rem;
    padding-top: 0.85rem;
    border-top: 1px solid var(--line-subtle);
  }

  .stat-num {
    font-size: 1.55rem;
    font-weight: 700;
    color: var(--gold-accent);
    line-height: 1.1;
  }

  .stat-label {
    font-size: 0.8rem;
    color: var(--ink-muted);
    margin-top: 0.15rem;
  }

  /* Agenda / 4-column index */
  .agenda-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 1.1rem;
    margin-top: 0.8rem;
  }

  .agenda-col {
    border-top: 4px solid var(--gold-bar);
    background: var(--bg-surface);
    border-right: 1px solid var(--line-subtle);
    border-bottom: 1px solid var(--line-subtle);
    border-left: 1px solid var(--line-subtle);
    padding: 1rem 1rem 1.1rem;
    border-radius: 0 0 6px 6px;
  }

  .agenda-step {
    font-size: 1.45rem;
    font-weight: 700;
    color: var(--gold-accent);
    line-height: 1.1;
    margin-bottom: 0.45rem;
  }

  /* Two-column editorial split */
  .split-2 {
    display: grid;
    grid-template-columns: 1.2fr 1fr;
    gap: 1.8rem;
    align-items: start;
  }

  .split-even {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.6rem;
    align-items: start;
  }

  .split-chart {
    display: grid;
    grid-template-columns: 1.65fr 1fr;
    gap: 1.4rem;
    align-items: center;
  }

  .chart-frame {
    background: var(--bg-surface);
    border: 1px solid var(--line-subtle);
    border-radius: 6px;
    padding: 0.45rem;
  }

  .chart-frame img {
    display: block;
    width: 100%;
    height: auto;
    border-radius: 4px;
  }

  .metric-list {
    border-left: 3px solid var(--gold-bar);
    padding-left: 1.1rem;
  }

  .metric-item + .metric-item {
    margin-top: 0.85rem;
    padding-top: 0.75rem;
    border-top: 1px solid var(--line-subtle);
  }

  .metric-val {
    font-size: 1.42rem;
    font-weight: 700;
    color: var(--gold-accent);
    line-height: 1.15;
  }

  .panel {
    background: var(--bg-surface);
    border: 1px solid var(--line-subtle);
    border-radius: 6px;
    padding: 0.9rem 1.05rem;
  }

  .panel-highlight {
    background: var(--bg-tint);
    border: 1px solid var(--gold-bar);
    border-radius: 6px;
    padding: 0.85rem 1.05rem;
  }

  /* Semantic tables */
  table {
    display: table;
    width: 100%;
    border-collapse: collapse;
    background: var(--bg-surface);
    font-size: 0.8rem;
    margin: 0.35rem 0;
  }

  th, td {
    border: 1px solid var(--line-subtle);
    padding: 0.42rem 0.6rem;
    text-align: left;
    vertical-align: top;
  }

  th {
    background: var(--bg-tint);
    color: var(--ink-primary);
    font-weight: 700;
    text-wrap: balance;
  }

  .compact-table th,
  .compact-table td {
    padding: 0.32rem 0.5rem;
    font-size: 0.75rem;
  }

  /* Pipeline flow */
  .pipe-row {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.85rem;
    margin: 0.6rem 0 0.9rem;
  }

  .pipe-box {
    background: var(--bg-surface);
    border: 1px solid var(--line-subtle);
    border-top: 4px solid var(--gold-bar);
    border-radius: 6px;
    padding: 0.75rem 0.8rem;
  }

  .tag-bull {
    color: var(--bull);
    font-weight: 700;
  }

  .tag-bear {
    color: var(--bear);
    font-weight: 700;
  }

  .ram-compare {
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    gap: 0.75rem;
    align-items: center;
    margin: 0.65rem 0;
  }

  .ram-box {
    background: var(--bg-surface);
    border: 1px solid var(--line-subtle);
    border-radius: 6px;
    padding: 0.75rem 0.85rem;
    text-align: center;
  }

  .ram-box.after {
    border-color: var(--gold-bar);
    background: var(--bg-tint);
  }

  @media (forced-colors: active) {
    section, .panel, .panel-highlight, .agenda-col, .pipe-box, .cover-rail, .ram-box, table, th, td {
      background: Canvas;
      color: CanvasText;
      border-color: CanvasText;
    }
    h2, .agenda-col, .pipe-box, .cover-rail {
      border-color: Highlight;
    }
  }
---

<!-- _class: cover -->
<!-- _paginate: false -->
<!-- _header: "" -->
<!-- _footer: "" -->

<div class="cover-main">
  <p class="muted">Đồ án Kỹ thuật lập trình &amp; Xử lý dữ liệu · Bản Simplify</p>
  <h1>Phân tích xu hướng giá &amp; khối lượng giao dịch XAU/USD (2004–2026)</h1>
  <p class="cover-sub">
    Quy trình làm sạch, tối ưu bộ nhớ và trực quan hóa dữ liệu vàng thế giới khung 15 phút bằng Python (Pandas &amp; Matplotlib).
  </p>
  <div class="cover-meta">
    <strong>Nhóm thực hiện:</strong> Mạnh (Nhóm trưởng) · Minh · Bảo · Bảo Bảo<br>
    <strong>Nguồn dữ liệu:</strong> Kaggle <code>XAU_15m_data.csv</code> · <strong>Ngày báo cáo:</strong> 15/12/2026
  </div>
</div>

<div class="cover-rail">
  <div class="cover-stat">
    <div class="stat-num">494,235</div>
    <div class="stat-label">Cây nến khung 15 phút (× 6 cột gốc)</div>
  </div>
  <div class="cover-stat">
    <div class="stat-num">260 tháng</div>
    <div class="stat-label">Từ 11/06/2004 đến 30/01/2026</div>
  </div>
  <div class="cover-stat">
    <div class="stat-num">-67.6% RAM</div>
    <div class="stat-label">Tối ưu 49.49 MB xuống 16.04 MB</div>
  </div>
</div>

---

<!-- _header: "XAU/USD 15m Analysis · Tổng quan" -->
<!-- _footer: "Bám sát 4 mục đề & kiến thức Pandas / Matplotlib cốt lõi" -->

## Nội dung trình bày (4 mục trọng tâm)

<div class="agenda-grid">
  <div class="agenda-col">
    <div class="agenda-step">01</div>
    <h3>Giới thiệu &amp; Dữ liệu</h3>
    <p>Ý nghĩa đề tài XAU/USD, quy mô 494,235 dòng, độ sạch nguyên bản và cấu trúc 6 cột.</p>
  </div>
  <div class="agenda-col">
    <div class="agenda-step">02</div>
    <h3>Làm sạch &amp; Tối ưu</h3>
    <p>Lọc dữ liệu, ép kiểu <code>astype</code>, tạo 4 cột <code>category</code> và giảm 67.6% bộ nhớ RAM.</p>
  </div>
  <div class="agenda-col">
    <div class="agenda-step">03</div>
    <h3>Phân tích &amp; Biểu đồ</h3>
    <p>Pipeline 4 bước chạy 1 lệnh, <code>groupby</code> + <code>loc</code> tìm đỉnh/đáy và 3 biểu đồ trực quan.</p>
  </div>
  <div class="agenda-col">
    <div class="agenda-step">04</div>
    <h3>Kết luận &amp; 2027</h3>
    <p>Tổng hợp xu hướng 22 năm, 3 kịch bản tham khảo năm 2027 và hướng mở rộng.</p>
  </div>
</div>

<div class="panel-highlight" style="margin-top: 1.15rem;">
  <strong>Định hướng bản Simplify:</strong> Loại bỏ các chỉ báo tài chính phức tạp ngoài chương trình, tập trung vào các thao tác Pandas chuẩn (<code>shape</code>, <code>isnull</code>, <code>duplicated</code>, <code>astype</code>, <code>category</code>, <code>groupby</code>, <code>loc/iloc</code>) và Matplotlib dễ đọc, dễ kiểm chứng.
</div>

---

<!-- _header: "Mục 1 · Giới thiệu đề tài & Dữ liệu" -->
<!-- _footer: "Nguồn: data/raw/XAU_15m_data.csv · src/step1_audit.py" -->

## 1.1 Bối cảnh & Lý do chọn đề tài XAU/USD (M15)

<div class="split-2">
  <div>
    <h3>Tại sao chọn giá vàng thế giới khung 15 phút?</h3>
    <ul>
      <li><strong>Tài sản trú ẩn vĩ mô:</strong> Vàng (<code>XAU/USD</code>) phản ánh nhạy bén các chu kỳ lạm phát, lãi suất và biến động địa chính trị trong suốt gần 22 năm.</li>
      <li><strong>Khung 15 phút giàu chi tiết:</strong> Đủ mịn để quan sát nhịp thanh khoản trong ngày theo 3 phiên Á – Âu – Mỹ và phân loại hành vi từng cây nến.</li>
      <li><strong>Phù hợp mục tiêu học phần:</strong> Dữ liệu đủ lớn để thực hành kiểm toán chất lượng, tối ưu RAM bằng kiểu dữ liệu và gom nhóm nhiều cấp.</li>
    </ul>
  </div>
  <div class="metric-list">
    <div class="metric-item">
      <div class="metric-val">~49.4× chuẩn</div>
      <p>494,235 dòng so với yêu cầu tối thiểu 10,000 dòng của đồ án.</p>
    </div>
    <div class="metric-item">
      <div class="metric-val">381.10 → 5,597.60</div>
      <p>Biên độ giá (USD/oz) từ vùng đáy 06/2004 đến đỉnh 01/2026.</p>
    </div>
    <div class="metric-item">
      <div class="metric-val">100% sạch gốc</div>
      <p>0 giá trị thiếu (<code>isnull</code>) và 0 dòng trùng lặp hoàn toàn.</p>
    </div>
  </div>
</div>

---

<!-- _header: "Mục 1 · Giới thiệu đề tài & Dữ liệu" -->
<!-- _footer: "Kiểm toán trực tiếp bằng step1_audit.py trên Pandas 3.1.2" -->

## 1.2 Kiểm toán quy mô & chất lượng dữ liệu gốc

<div class="split-2">
  <div>
    <table aria-label="Kết quả kiểm toán bước 1">
      <thead>
        <tr>
          <th scope="col">Tiêu chí kiểm tra</th>
          <th scope="col">Kết quả thực tế</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <th scope="row">Tệp nguồn</th>
          <td><code>XAU_15m_data.csv</code> (Kaggle, phân tách <code>;</code>)</td>
        </tr>
        <tr>
          <th scope="row">Dung lượng đĩa</th>
          <td><strong>24.42 MB</strong></td>
        </tr>
        <tr>
          <th scope="row">Kích thước (<code>shape</code>)</th>
          <td><strong>494,235 dòng × 6 cột</strong> (Đạt chuẩn &gt; 10,000)</td>
        </tr>
        <tr>
          <th scope="row">Khoảng thời gian</th>
          <td><code>2004-06-11 07:15</code> → <code>2026-01-30 23:45</code></td>
        </tr>
        <tr>
          <th scope="row">Giá trị thiếu (<code>isnull</code>)</th>
          <td><strong>0</strong> trên toàn bộ 6 cột</td>
        </tr>
        <tr>
          <th scope="row">Trùng lặp (<code>duplicated</code>)</th>
          <td><strong>0</strong> dòng trùng hoàn toàn</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="panel">
    <h3>5 dòng đầu tiên (<code>df.iloc[:5]</code>)</h3>
    <table class="compact-table" aria-label="Mẫu 5 dòng dữ liệu đầu">
      <thead>
        <tr>
          <th scope="col">Date</th>
          <th scope="col">Open</th>
          <th scope="col">High</th>
          <th scope="col">Low</th>
          <th scope="col">Close</th>
          <th scope="col">Vol</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>2004.06.11 07:15</td><td>384.0</td><td>384.3</td><td>383.8</td><td>384.3</td><td>12</td></tr>
        <tr><td>2004.06.11 07:30</td><td>383.8</td><td>384.3</td><td>383.6</td><td>383.8</td><td>12</td></tr>
        <tr><td>2004.06.11 07:45</td><td>383.3</td><td>383.8</td><td>383.3</td><td>383.8</td><td>20</td></tr>
        <tr><td>2004.06.11 08:00</td><td>383.8</td><td>384.1</td><td>383.6</td><td>383.6</td><td>8</td></tr>
        <tr><td>2004.06.11 08:15</td><td>383.6</td><td>384.3</td><td>383.5</td><td>383.5</td><td>20</td></tr>
      </tbody>
    </table>
    <p class="muted" style="margin-top: 0.5rem;">Chuỗi ngày được đọc dạng chuỗi và ép chuẩn sang <code>datetime64[us]</code> ở Bước 2.</p>
  </div>
</div>

---

<!-- _header: "Mục 1 · Giới thiệu đề tài & Dữ liệu" -->
<!-- _footer: "Tài liệu tham chiếu: docs_slides/A2_Manh_data_schema.docx" -->

## 1.3 Cấu trúc 6 thuộc tính gốc (Data Schema)

<table aria-label="Mô tả cấu trúc 6 cột gốc">
  <thead>
    <tr>
      <th scope="col">Cột</th>
      <th scope="col">Kiểu gốc</th>
      <th scope="col">Sau tối ưu</th>
      <th scope="col">Ý nghĩa &amp; Vai trò phân tích</th>
      <th scope="col">Miền giá trị thực tế</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row"><code>Date</code></th>
      <td><code>str</code></td>
      <td><code>datetime64[us]</code></td>
      <td>Mốc thời gian mở nến 15 phút; tách Năm, Tháng và Giờ giao dịch.</td>
      <td>11/06/2004 → 30/01/2026</td>
    </tr>
    <tr>
      <th scope="row"><code>Open</code></th>
      <td><code>float64</code></td>
      <td><code>float32</code></td>
      <td>Giá mở cửa đầu chu kỳ 15 phút (USD/oz), đối chiếu hướng nến với Close.</td>
      <td>381.30 → 5,585.79 USD</td>
    </tr>
    <tr>
      <th scope="row"><code>High</code></th>
      <td><code>float64</code></td>
      <td><code>float32</code></td>
      <td>Mức giá cao nhất trong 15 phút, dùng tìm đỉnh giá toàn giai đoạn.</td>
      <td>Tối đa <strong>5,597.60 USD</strong></td>
    </tr>
    <tr>
      <th scope="row"><code>Low</code></th>
      <td><code>float64</code></td>
      <td><code>float32</code></td>
      <td>Mức giá thấp nhất trong 15 phút, dùng xác định đáy giá lịch sử.</td>
      <td>Tối thiểu <strong>381.10 USD</strong></td>
    </tr>
    <tr>
      <th scope="row"><code>Close</code></th>
      <td><code>float64</code></td>
      <td><code>float32</code></td>
      <td>Giá đóng cửa cuối kỳ — cột trọng tâm tính trung bình tháng/năm.</td>
      <td>381.30 → 5,585.90 USD</td>
    </tr>
    <tr>
      <th scope="row"><code>Volume</code></th>
      <td><code>int64</code></td>
      <td><code>int32</code></td>
      <td>Tick Volume (số nhịp biến động giá trong 15 phút), đo thanh khoản.</td>
      <td>TB 988 · Max <strong>129,960</strong></td>
    </tr>
  </tbody>
</table>

---

<!-- _header: "Mục 2 · Làm sạch & Tối ưu bộ nhớ" -->
<!-- _footer: "Code thực thi: src/step2_clean.py -> data/processed/xau_15m_clean.csv" -->

## 2.1 Quy trình làm sạch & Tối ưu bộ nhớ (`astype` / `category`)

<div class="split-2">
  <div class="panel">
    <h3>3 bước xử lý trong <code>clean_and_optimize()</code></h3>
    <ul>
      <li><strong>Lọc an toàn dữ liệu:</strong> Chạy <code>drop_duplicates(subset=["Date"])</code>, <code>dropna()</code>, lọc giá <code>&gt; 0</code> và <code>Volume &gt;= 0</code> (giữ đủ <strong>494,235</strong> dòng).</li>
      <li><strong>Chuẩn hóa thời gian:</strong> Parse cột <code>Date</code> theo định dạng <code>%Y.%m.%d %H:%M</code>, sắp xếp tăng dần và <code>reset_index(drop=True)</code>.</li>
      <li><strong>Ép kiểu tiết kiệm RAM:</strong> 4 cột giá về <code>float32</code>, <code>Volume</code> về <code>int32</code>, <code>Year</code> về <code>int16</code> và 3 cột nhãn lặp về <code>category</code>.</li>
    </ul>
  </div>
  <div>
    <div class="ram-compare">
      <div class="ram-box">
        <div class="muted">Trước tối ưu</div>
        <div class="stat-num" style="color: var(--ink-primary);">49.49 MB</div>
        <div class="muted"><code>object</code>, <code>float64</code>, <code>int64</code></div>
      </div>
      <div class="accent" style="font-size: 1.5rem;">→</div>
      <div class="ram-box after">
        <div class="muted">Sau tối ưu</div>
        <div class="stat-num">16.04 MB</div>
        <div class="muted"><strong>Giảm 67.6% RAM</strong></div>
      </div>
    </div>
    <div class="panel" style="margin-top: 0.7rem;">
      <h3>Kiểm soát sai số khi ép <code>float32</code></h3>
      <p>Sai số làm tròn tối đa của <code>float32</code> chỉ khoảng <strong>~0.00023 USD</strong> — nhỏ hơn rất nhiều so với bước giá <code>0.01 USD</code> của vàng, không ảnh hưởng kết quả phân tích.</p>
    </div>
  </div>
</div>

---

<!-- _header: "Mục 2 · Làm sạch & Tối ưu bộ nhớ" -->
<!-- _footer: "Tổng cộng 10 cột sau làm sạch · Bộ nhớ còn 16.04 MB" -->

## 2.2 Tạo 4 cột phân loại & Thách thức dữ liệu thực tế

<table aria-label="4 cột dữ liệu bổ sung sau làm sạch">
  <thead>
    <tr>
      <th scope="col">Cột mới</th>
      <th scope="col">Kiểu dữ liệu</th>
      <th scope="col">Quy tắc tạo từ dữ liệu gốc</th>
      <th scope="col">Mục đích sử dụng</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row"><code>Year</code></th>
      <td><code>int16</code></td>
      <td><code>Date.dt.year</code> (2004 → 2026)</td>
      <td>Gom nhóm Volume và giá TB theo từng năm.</td>
    </tr>
    <tr>
      <th scope="row"><code>Year_Month</code></th>
      <td><code>category</code></td>
      <td><code>Date.dt.strftime("%Y-%m")</code> (260 tháng)</td>
      <td>Vẽ xu hướng dài hạn và tìm tháng đỉnh/đáy.</td>
    </tr>
    <tr>
      <th scope="row"><code>Session</code></th>
      <td><code>category</code></td>
      <td>Á (00–07h) · Âu (08–14h) · Mỹ (15–23h)</td>
      <td>So sánh thanh khoản theo khung giờ trong ngày.</td>
    </tr>
    <tr>
      <th scope="row"><code>Candle_Type</code></th>
      <td><code>category</code></td>
      <td><span class="tag-bull">▲ Tăng</span> (Close &gt; Open) · <span class="tag-bear">▼ Giảm</span> (Close &lt; Open) · ■ Đi ngang</td>
      <td>Thống kê tỷ lệ nến 15 phút trên toàn bộ 22 năm.</td>
    </tr>
  </tbody>
</table>

<div class="panel-highlight" style="margin-top: 0.7rem;">
  <strong>Thách thức dữ liệu thực tế cần lưu ý:</strong> Thị trường vàng nghỉ giao dịch cuối tuần và ngày lễ nên cột <code>Date</code> có khoảng trống tự nhiên — nhóm <strong>giữ nguyên dữ liệu thực tế</strong>, không tự điền giá giả; các phiên Á – Âu – Mỹ chia theo giờ gốc ghi nhận trong bộ CSV Kaggle để so sánh tương đối.
</div>

---

<!-- _header: "Mục 3 · Phân tích & Trực quan hóa" -->
<!-- _footer: "Chạy toàn bộ với 1 lệnh: python src/main_pipeline.py (~4.5–7.5 giây)" -->

## 3.1 Kiến trúc Pipeline 4 bước & Kỹ thuật Pandas sử dụng

<div class="pipe-row">
  <div class="pipe-box">
    <h3>Step 1 · Audit</h3>
    <p><code>step1_audit.py</code></p>
    <p class="muted">Đọc CSV <code>sep=";"</code>, kiểm tra <code>shape</code>, <code>isnull()</code>, <code>duplicated()</code>, <code>iloc[:5]</code>.</p>
  </div>
  <div class="pipe-box">
    <h3>Step 2 · Clean</h3>
    <p><code>step2_clean.py</code></p>
    <p class="muted">Lọc giá hợp lệ, ép <code>astype</code>, tạo <code>category</code>, xuất <code>xau_15m_clean.csv</code>.</p>
  </div>
  <div class="pipe-box">
    <h3>Step 3 · Analyze</h3>
    <p><code>step3_analyze.py</code></p>
    <p class="muted"><code>groupby</code> theo tháng/năm/phiên, tìm đỉnh/đáy bằng <code>loc</code> + <code>idxmax/idxmin</code>.</p>
  </div>
  <div class="pipe-box">
    <h3>Step 4 · Charts</h3>
    <p><code>step4_charts.py</code></p>
    <p class="muted">Xuất 3 biểu đồ PNG độ phân giải 150 DPI vào thư mục <code>charts/</code>.</p>
  </div>
</div>

<div class="panel">
  <strong>Điều phối tự động (<code>src/main_pipeline.py</code>):</strong> Nối tiếp Step 1 → Step 4 trong một lần chạy duy nhất (~4.5–7.5 giây trên toàn bộ 494,235 dòng), tự cấu hình backend <code>Agg</code> để xuất ảnh ổn định không cần màn hình đồ họa.
</div>

---

<!-- _header: "Mục 3 · Phân tích & Trực quan hóa" -->
<!-- _footer: "Số liệu đối chiếu trực tiếp từ output của step3_analyze.py" -->

## 3.2 Kết quả phân tích tổng hợp (`groupby` & `loc`)

<div class="split-2">
  <div>
    <div class="panel-highlight" style="margin-bottom: 0.7rem;">
      <h3>Đỉnh &amp; Đáy theo giá đóng cửa trung bình tháng</h3>
      <ul>
        <li><strong>Tháng cao nhất:</strong> <code>2026-01</code> — <strong>4,775.48 USD</strong> (đỉnh nến High: 5,597.60 USD)</li>
        <li><strong>Tháng thấp nhất:</strong> <code>2004-06</code> — <strong>392.05 USD</strong> (đáy nến Low: 381.10 USD)</li>
      </ul>
    </div>
    <table class="compact-table" aria-label="Giá vàng đóng cửa trung bình các năm mốc">
      <thead>
        <tr>
          <th scope="col">Năm mốc</th>
          <th scope="col">Close TB</th>
          <th scope="col">High Max</th>
          <th scope="col">Volume TB</th>
        </tr>
      </thead>
      <tbody>
        <tr><th scope="row">2004</th><td>413.66 USD</td><td>456.30</td><td>19.8</td></tr>
        <tr><th scope="row">2011</th><td>1,581.19 USD</td><td>1,920.61</td><td>607.7</td></tr>
        <tr><th scope="row">2015</th><td>1,159.79 USD</td><td>1,307.53</td><td>912.5</td></tr>
        <tr><th scope="row">2020</th><td>1,772.55 USD</td><td>2,074.87</td><td>1,154.2</td></tr>
        <tr><th scope="row">2024</th><td>2,388.67 USD</td><td>2,790.09</td><td>1,605.4</td></tr>
        <tr><th scope="row">2025</th><td>3,404.90 USD</td><td>4,550.16</td><td>2,890.6</td></tr>
        <tr><th scope="row">2026 (T1)</th><td><strong>4,775.48 USD</strong></td><td><strong>5,597.60</strong></td><td><strong>15,233.0</strong></td></tr>
      </tbody>
    </table>
  </div>
  <div>
    <h3>Thống kê theo Phiên giao dịch</h3>
    <table class="compact-table" aria-label="Thống kê theo phiên giao dịch">
      <thead>
        <tr>
          <th scope="col">Phiên</th>
          <th scope="col">Số nến</th>
          <th scope="col">Volume TB</th>
        </tr>
      </thead>
      <tbody>
        <tr><th scope="row">Phiên Á (00h–07h)</th><td>151,338</td><td>615.61</td></tr>
        <tr><th scope="row">Phiên Âu (08h–14h)</th><td>153,300</td><td>950.39</td></tr>
        <tr><th scope="row">Phiên Mỹ (15h–23h)</th><td>189,597</td><td><strong>1,315.66</strong></td></tr>
      </tbody>
    </table>
    <h3 style="margin-top: 0.85rem;">Tỷ lệ loại nến 15 phút</h3>
    <table class="compact-table" aria-label="Tỷ lệ loại nến 15 phút">
      <thead>
        <tr>
          <th scope="col">Loại nến</th>
          <th scope="col">Số lượng</th>
          <th scope="col">Tỷ lệ</th>
        </tr>
      </thead>
      <tbody>
        <tr><th scope="row"><span class="tag-bull">▲ Tăng</span></th><td>238,298</td><td><strong>48.22%</strong></td></tr>
        <tr><th scope="row"><span class="tag-bear">▼ Giảm</span></th><td>235,716</td><td>47.69%</td></tr>
        <tr><th scope="row">■ Đi ngang</th><td>20,221</td><td>4.09%</td></tr>
      </tbody>
    </table>
  </div>
</div>

---

<!-- _header: "Mục 3 · Phân tích & Trực quan hóa" -->
<!-- _footer: "Biểu đồ 1/3 · charts/C1_trend_monthly.png" -->

## 3.3 Biểu đồ C1: Xu hướng giá đóng cửa trung bình theo tháng

<div class="split-chart">
  <div class="chart-frame">
    <img src="../charts/C1_trend_monthly.png" alt="Biểu đồ đường giá vàng đóng cửa trung bình theo tháng từ 2004-06 đến 2026-01">
  </div>
  <div>
    <h3>Nhận xét chính từ 260 tháng</h3>
    <ul>
      <li><strong>Tăng trưởng hơn 12 lần:</strong> Từ mức trung bình <code>392.05 USD</code> (06/2004) vươn lên đỉnh <code>4,775.48 USD</code> (01/2026).</li>
      <li><strong>Hai chu kỳ tích lũy – điều chỉnh:</strong> Tạo đỉnh cục bộ năm 2011–2012 rồi lùi về vùng 1,159.79 USD (2015) trước khi hồi phục ổn định từ 2019.</li>
      <li><strong>Giai đoạn bứt phá mạnh (2024–2026):</strong> Đường giá dốc đứng rõ rệt từ 2,388.67 USD (2024) lên 3,404.90 USD (2025) và đầu 2026.</li>
    </ul>
  </div>
</div>

---

<!-- _header: "Mục 3 · Phân tích & Trực quan hóa" -->
<!-- _footer: "Biểu đồ 2/3 · charts/C2_volume_year_session.png" -->

## 3.4 Biểu đồ C2: Khối lượng giao dịch TB theo năm và phiên

<div class="split-chart">
  <div class="chart-frame">
    <img src="../charts/C2_volume_year_session.png" alt="Biểu đồ cột khối lượng giao dịch trung bình theo năm và phiên Á Âu Mỹ">
  </div>
  <div>
    <h3>Nhịp thanh khoản theo phiên &amp; năm</h3>
    <ul>
      <li><strong>Phiên Mỹ áp đảo:</strong> Volume TB đạt <code>1,315.66</code> — gấp <strong>2.14 lần</strong> phiên Á (<code>615.61</code>) và cao hơn 38% so với phiên Âu (<code>950.39</code>).</li>
      <li><strong>Trùng giờ giao thoa Âu – Mỹ:</strong> Khung 15h–23h trùng thời điểm công bố tin kinh tế Mỹ nên dòng tiền sôi động nhất.</li>
      <li><strong>Bùng nổ thanh khoản 2025–2026:</strong> Riêng tháng 01/2026 ghi nhận Volume TB tăng vọt lên <code>15,233.03</code> (phiên Mỹ vượt 21,000).</li>
    </ul>
  </div>
</div>

---

<!-- _header: "Mục 3 · Phân tích & Trực quan hóa" -->
<!-- _footer: "Biểu đồ 3/3 · charts/C3_candle_type.png" -->

## 3.5 Biểu đồ C3: Tỷ lệ nến Tăng / Giảm / Đi ngang (M15)

<div class="split-chart">
  <div class="chart-frame">
    <img src="../charts/C3_candle_type.png" alt="Biểu đồ cột tỷ lệ ba loại nến Tăng, Giảm, Đi ngang trên khung 15 phút">
  </div>
  <div>
    <h3>Cấu trúc vi mô từng cây nến 15 phút</h3>
    <ul>
      <li><span class="tag-bull">▲ Nến Tăng:</span> <strong>48.22%</strong> (238,298 nến) — nhỉnh hơn nhẹ so với nến Giảm.</li>
      <li><span class="tag-bear">▼ Nến Giảm:</span> <strong>47.69%</strong> (235,716 nến) — chênh lệch chỉ <code>0.53</code> điểm phần trăm.</li>
      <li><strong>■ Đi ngang:</strong> <strong>4.09%</strong> (20,221 nến) — giá mở và đóng cửa bằng nhau.</li>
    </ul>
    <div class="panel-highlight" style="margin-top: 0.7rem;">
      <strong>Ý nghĩa:</strong> Ở khung ngắn 15 phút, lực mua và bán gần như cân bằng; đà tăng dài hạn 22 năm đến từ biên độ bứt phá lớn hơn ở các nhịp tăng chứ không phải tần suất nến xanh áp đảo.
    </div>
  </div>
</div>

---

<!-- _header: "Mục 4 · Kết luận & Kịch bản 2027" -->
<!-- _footer: "Tài liệu tham chiếu: docs_slides/D4_Manh_forecast_2027.docx" -->

## 4.1 Ba kịch bản tham khảo xu hướng năm 2027

<p>Vì dữ liệu lịch sử dừng tại <strong>30/01/2026</strong> và không chứa biến vĩ mô tương lai, nhóm xây dựng 3 kịch bản tham chiếu định tính thay vì dự báo một con số tuyệt đối:</p>

<table aria-label="Ba kịch bản xu hướng giá vàng năm 2027" style="margin-top: 0.6rem;">
  <thead>
    <tr>
      <th scope="col">Kịch bản 2027</th>
      <th scope="col">Bối cảnh giả định</th>
      <th scope="col">Diễn biến dự kiến của giá vàng</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">1. Kịch bản cơ sở</th>
      <td>Lạm phát ổn định, chính sách lãi suất điều chỉnh thận trọng theo lộ trình.</td>
      <td>Duy trì xu hướng đi lên vừa phải theo đà dài hạn, xen kẽ các nhịp điều chỉnh ngắn hạn.</td>
    </tr>
    <tr>
      <th scope="row">2. Kịch bản tích cực</th>
      <td>Bất ổn địa chính trị gia tăng hoặc ngân hàng trung ương hạ lãi suất mạnh.</td>
      <td>Dòng tiền trú ẩn đẩy giá tiếp tục lập vùng đỉnh mới đi kèm khối lượng giao dịch duy trì cao.</td>
    </tr>
    <tr>
      <th scope="row">3. Kịch bản thận trọng</th>
      <td>Lãi suất neo cao lâu hơn kỳ vọng hoặc áp lực chốt lời sau giai đoạn tăng nóng.</td>
      <td>Giá bước vào nhịp điều chỉnh kỹ thuật hoặc đi ngang tích lũy kéo dài trước khi xác lập xu hướng mới.</td>
    </tr>
  </tbody>
</table>

---

<!-- _header: "Mục 4 · Kết luận & Kịch bản 2027" -->
<!-- _footer: "Tóm tắt giá trị thực tiễn & định hướng phát triển" -->

## 4.2 Kết luận thực tiễn & Hướng phát triển tiếp theo

<div class="split-even">
  <div class="panel">
    <h3>Giá trị thực tiễn từ đồ án</h3>
    <ul>
      <li><strong>Bức tranh dài hạn 22 năm:</strong> Hiểu rõ chu kỳ tăng – tích lũy – bứt phá của vàng qua các giai đoạn 2004–2026.</li>
      <li><strong>Nhận diện khung giờ thanh khoản:</strong> Phiên Mỹ (15h–23h) là tâm điểm giao dịch, cao gấp đôi phiên Á.</li>
      <li><strong>Kỷ luật xử lý dữ liệu:</strong> Kiểm toán <code>isnull</code> / <code>duplicated</code> và ép kiểu giúp tiết kiệm <strong>67.6% RAM</strong> trước khi phân tích.</li>
    </ul>
  </div>
  <div class="panel-highlight">
    <h3>Giới hạn &amp; Hướng mở rộng</h3>
    <ul>
      <li><strong>Phạm vi hiện tại:</strong> Chỉ phân tích đơn biến giá và Tick Volume trên tập dữ liệu lịch sử.</li>
      <li><strong>Ghép biến vĩ mô:</strong> Bổ sung dữ liệu lãi suất FED, chỉ số DXY và lạm phát CPI ở học phần sau.</li>
      <li><strong>Dự báo định lượng:</strong> Mở rộng sang mô hình chuỗi thời gian (ARIMA, Prophet hoặc LSTM) khi có thêm chuỗi dữ liệu vĩ mô.</li>
    </ul>
  </div>
</div>

---

<!-- _header: "Mục 4 · Tổng kết & Phân công" -->
<!-- _footer: "Repository: github.com/ngoducmanh-nrd/xauusd-15m-analysis" -->

## 4.3 Tổng kết đóng góp của nhóm & Hỏi đáp

<table aria-label="Phân công thực hiện dự án bản Simplify">
  <thead>
    <tr>
      <th scope="col">Thành viên</th>
      <th scope="col">Vai trò &amp; Nhiệm vụ chính</th>
      <th scope="col">Sản phẩm bàn giao</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Mạnh (Nhóm trưởng)</th>
      <td>Kiểm toán dữ liệu, làm sạch &amp; tối ưu RAM, Schema (A2), Kịch bản 2027 (D4), Biên bản (E4).</td>
      <td><code>step1_audit.py</code>, <code>step2_clean.py</code>, <code>A2/D4/E4</code></td>
    </tr>
    <tr>
      <th scope="row">Minh</th>
      <td>Phân tích <code>groupby</code> tháng/năm/phiên, tìm đỉnh/đáy (<code>loc</code>) và vẽ 3 biểu đồ Matplotlib.</td>
      <td><code>step3_analyze.py</code>, <code>step4_charts.py</code>, <code>charts/*.png</code></td>
    </tr>
    <tr>
      <th scope="row">Bảo</th>
      <td>Chuẩn hóa pipeline tổng hợp 1 lệnh chạy nối tiếp 4 bước &amp; kiểm thử đầu ra.</td>
      <td><code>main_pipeline.py</code></td>
    </tr>
    <tr>
      <th scope="row">Bảo Bảo</th>
      <td>Nội dung giới thiệu dataset (Pitching), báo cáo số liệu, thiết kế slide &amp; thuyết trình.</td>
      <td><code>A4</code>, <code>Report_Simplify</code>, <code>Slide_Simplify</code></td>
    </tr>
  </tbody>
</table>

<div class="panel-highlight" style="margin-top: 0.9rem; text-align: center;">
  <strong>Cảm ơn Thầy/Cô và các bạn đã lắng nghe!</strong><br>
  Sẵn sàng chạy trực tiếp <code>python src/main_pipeline.py</code> và giải đáp câu hỏi.
</div>
