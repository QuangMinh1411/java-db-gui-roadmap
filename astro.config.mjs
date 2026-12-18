import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://quangminh1411.github.io',
  base: '/java-db-gui-roadmap',
  integrations: [
    starlight({
      title: 'Java DB & GUI — 6 Tháng',
      locales: {
        root: { label: 'Tiếng Việt', lang: 'vi' },
      },
      social: [
        {
          icon: 'github',
          label: 'GitHub',
          href: 'https://github.com/QuangMinh1411/java-db-gui-roadmap',
        },
      ],
      customCss: ['./src/styles/custom.css'],
      sidebar: [
        {
          label: 'Điều khiển & Tổng quan',
          items: [
            { label: 'Tổng quan lộ trình', link: '/' },
            { label: 'Tracker (Ngày/Tuần/Tháng/Quý)', slug: 'tracker' },
            { label: '9 Dự án (MP / QP / CAP)', slug: 'projects' },
            { label: '20 Sách tham khảo', slug: 'books' },
          ],
        },
        {
          label: 'Quý 1 — Nền tảng (T1–T3)',
          items: [
            { label: 'Tháng 1 (Tuần 01–04)', autogenerate: { directory: 'roadmap/q1/m1' } },
            { label: 'Tháng 2 (Tuần 05–08)', autogenerate: { directory: 'roadmap/q1/m2' } },
            { label: 'Tháng 3 (Tuần 09–12)', autogenerate: { directory: 'roadmap/q1/m3' } },
          ],
        },
        {
          label: 'Quý 2 — Production ERP (T4–T6)',
          items: [
            { label: 'Tháng 4 (Tuần 13–16)', autogenerate: { directory: 'roadmap/q2/m4' } },
            { label: 'Tháng 5 (Tuần 17–20)', autogenerate: { directory: 'roadmap/q2/m5' } },
            { label: 'Tháng 6 (Tuần 21–24)', autogenerate: { directory: 'roadmap/q2/m6' } },
          ],
        },
      ],
    }),
  ],
});
