-- TB Đào tạo – cấu trúc cơ sở dữ liệu D1 (máy chủ cũng tự tạo nếu chưa có)
CREATE TABLE IF NOT EXISTS docs (k TEXT PRIMARY KEY, v TEXT, d INTEGER NOT NULL DEFAULT 0, ver INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS docs_ver ON docs(ver);
CREATE TABLE IF NOT EXISTS meta (id INTEGER PRIMARY KEY CHECK (id = 1), ver INTEGER NOT NULL);
INSERT OR IGNORE INTO meta (id, ver) VALUES (1, 0);
