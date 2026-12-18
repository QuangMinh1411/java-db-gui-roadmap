# Java Database + Java GUI — Lộ trình 6 tháng (Astro Starlight)

Dự án Docs-as-Code được sinh sẵn từ file `data/Lo_Trinh_Java_Database_GUI_6_Thang-v5.xlsx`, tích hợp **Tracker 4 cấp** (Ngày / Tuần / Tháng / Quý), **9 dự án**, **20 sách tham khảo**, **22 tiêu chí năng lực** và sao lưu/khôi phục JSON.

## Khởi chạy cục bộ

```powershell
npm install
npm run dev
```

Mở trình duyệt tại `http://localhost:4321/java-db-gui-roadmap/`.

> **Lưu ý:** Nếu bạn đã chạy `npm create astro@latest -- --template starlight` với phiên bản mới hơn, hãy giữ `package.json`, `tsconfig.json`, `src/content.config.ts` do lệnh tạo mới sinh ra rồi chép các thư mục `data/`, `scripts/`, `src/components/`, `src/content/docs/`, `src/data/`, `src/styles/`, `astro.config.mjs` và `.github/` sang.

## Kiểm tra build trước khi push

```powershell
npm run build
npm run preview
```

## Đẩy lên GitHub & bật GitHub Pages

1. Tạo repository **Public** tên `java-db-gui-roadmap` tại `https://github.com/QuangMinh1411`.
2. Chạy trong thư mục này (sau khi `npm install` để có sẵn `package-lock.json`):

```powershell
git init
git add .
git commit -m "feat: Astro Starlight Java DB & GUI Roadmap 6 thang"
git branch -M main
git remote add origin https://github.com/QuangMinh1411/java-db-gui-roadmap.git
git push -u origin main
```

3. Vào **Settings → Pages → Build and deployment → Source**, chọn **GitHub Actions**.
4. Vào tab **Actions** theo dõi workflow `Deploy Astro Starlight to GitHub Pages`. Trang sẽ hoạt động tại:
   `https://quangminh1411.github.io/java-db-gui-roadmap/`

## Cập nhật lại dữ liệu từ Excel

Khi sửa lịch học (`Dashboard_Tracker!C5:C7`) hoặc nội dung trong file `data/Lo_Trinh_Java_Database_GUI_6_Thang-v5.xlsx`:

```powershell
python -m pip install openpyxl
npm run sync
npm run build
git add .
git commit -m "chore: update roadmap data from excel"
git push
```

Trạng thái đã đánh dấu trong trình duyệt (`localStorage`) được giữ nguyên chừng nào các mã `M1-W01-D1`, `W01-BT1`, `MP-01`, `BOOK-01`, `Q1-01` không đổi. Khi đổi máy Windows/MacBook, hãy dùng nút **Xuất JSON / Nhập JSON** trong trang Tracker.
