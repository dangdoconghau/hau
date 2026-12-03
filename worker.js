/* TB Đào tạo – điểm vào khi chạy dạng Cloudflare Worker (Workers Builds).
   /api/* -> máy chủ dữ liệu (dùng chung mã với Pages Functions); còn lại -> trang tĩnh index.html */
import { onRequest } from './functions/api/[[path]].js';

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === '/api' || url.pathname.startsWith('/api/')) {
      const path = url.pathname.slice(4).split('/').filter(Boolean);
      return onRequest({ request, env, params: { path } });
    }
    return env.ASSETS.fetch(request);
  },
};
