<p align="right">
  <a href="README.md">English</a> · <strong>Tiếng Việt</strong>
</p>

# hilody-skins

Kho skin chính thức cho [Hilody](https://github.com/hilody/hilody).

## Skin là gì?

Skin của Hilody là gói giao diện **thuần dữ liệu** (`skin.json` + hình ảnh tĩnh và/hoặc tệp Lottie JSON). Skin **không chạy mã**, **không gọi mạng** và **không cần màn xin quyền**.

Đợt đầu hỗ trợ skin thanh tua (`seekbar`); skin bìa (`cover`) và skin cả ứng dụng (`app`) sẽ được bổ sung ở các phiên bản sau.

## Cài đặt

> **Đang phát triển**: **Cửa hàng skin** và tính năng cài skin thủ công từ tệp `.zip` chưa có trong bản phát hành Hilody hiện tại; hai tính năng này sẽ có ở phiên bản Hilody kế tiếp.

Khi phiên bản mới phát hành:

1. Hilody sẽ tích hợp sẵn kho này trong **Cửa hàng skin** (dùng chung trang danh sách Repository với Kho plugin).
2. Nếu muốn thêm thủ công, dùng đường dẫn danh mục sau:
   ```
   https://raw.githubusercontent.com/hilody/hilody-skins/main/skins.json
   ```
3. Bạn cũng sẽ có thể cài thủ công từng tệp `.zip` đã đóng gói trong [`dist/`](./dist/).

## Danh sách Skin Thanh Tua (28)

<details>
<summary>Xem toàn bộ 28 skin thanh tua</summary>

| ID | Tên | Phiên bản | Phong cách |
| :--- | :--- | :---: | :--- |
| `aurora` | Cực quang | 2 | Sóng phản chiếu chuyển màu xanh ngọc sang tím, phát sáng |
| `aurora-strands` | Dải cực quang | 1 | Bốn sợi sóng phát sáng chuyển màu xanh ngọc sang tím, nhún nhịp theo âm nhạc |
| `autumn` | Mùa thu lá bay | 3 | Sắc thu ấm áp cùng lá phong rơi nhẹ |
| `bubble` | Bọt khí | 3 | Hàng chấm ngọc bích với bọt khí nổi lên |
| `car` | Xe dạo phố | 4 | Xe hơi cổ điển lướt trên thanh mảnh |
| `cassette` | Băng cát-xét | 3 | Cuộn băng cát-xét quay bánh răng khi phát nhạc |
| `cat` | Mèo đi dạo | 3 | Mèo con bước trên thanh, cuộn mình ngủ khi tạm dừng |
| `coffee` | Tách cà phê | 3 | Tách cà phê ấm trượt trên thanh kèm làn khói nhẹ |
| `firefly` | Đom đóm | 3 | Hàng chấm phát sáng cùng đom đóm bay lượn |
| `firefly-strands` | Dải đom đóm | 1 | Hai sợi ánh sáng vàng ấm gom vào điểm tròn cùng đàn đom đóm bay lên |
| `fish` | Cá bơi | 3 | Cá nhỏ bơi lượn trên dòng sóng êm |
| `flame` | Ngọn lửa | 3 | Vạch sóng đổi màu vàng sang đỏ kèm tia lửa |
| `ghost` | Bóng ma nhỏ | 3 | Bóng ma nhỏ nhấp nhô trên đường sóng |
| `heartbeat` | Nhịp tim | 3 | Đường sóng nhịp nhàng cùng trái tim bay bổng |
| `matrix` | Ma trận xanh | 3 | Vạch sóng cyberpunk xanh neon kèm khối mã bay lên |
| `nebula-strands` | Tinh vân | 2 | Bốn sợi sóng đổi sắc từng sợi gom qua ngôi sao phát sáng cùng bụi sao lấp lánh |
| `neon` | Neon | 2 | Vạch dày hồng sang xanh phát sáng, thuần khai báo |
| `notes` | Nốt nhạc | 3 | Đường sóng theo nhạc kèm nốt nhạc bay ra |
| `ocean` | Sóng biển | 2 | Sóng đại dương chuyển sắc xanh thẳm, tung bọt nước |
| `rainbow` | Cầu vồng | 2 | Sóng phản chiếu đa sắc viền neon |
| `rocket` | Tàu vũ trụ | 6 | Tàu vũ trụ lướt trên sóng, phụt lửa động cơ |
| `runner` | Người chạy | 3 | Người que chạy trên thanh mảnh, đứng lại khi dừng |
| `sakura` | Hoa anh đào | 3 | Đường sóng hồng phấn kèm cánh hoa anh đào rơi |
| `sakura-strands` | Dải anh đào | 2 | Ba sợi lụa hồng phấn trôi êm, thu gom qua cánh hoa đào cùng cánh hoa khẽ rơi |
| `snail` | Ốc sên | 3 | Ốc sên bò để lại vệt màu cố định |
| `starfall` | Mưa sao băng | 4 | Đường sóng vàng kim kèm ngôi sao lấp lánh |
| `sunset` | Hoàng hôn | 2 | Dãy đồi hoàng hôn đỏ thẫm sang vàng nắng |
| `vinyl` | Đĩa than | 2 | Đĩa than (Lottie) quay ở đầu thanh, đổi màu theo theme |

</details>

## Cấu trúc Thư mục

Mỗi skin nằm trong `src/<loại>/<id>/` và được đóng gói ra `dist/<id>/` cùng tệp danh mục [`skins.json`](./skins.json) ở thư mục gốc:

```text
src/seekbar/<id>/
├── skin.json                    # tệp khai báo (bắt buộc, ≤ 256 KiB / 262.144 byte)
├── preview/
│   ├── seekbar-light.webp       # 800 × 320 px, ≤ 100 KiB / 102.400 byte
│   └── seekbar-dark.webp        # (hoặc một ảnh preview dùng chung cho cả hai theme)
└── assets/                      # tuỳ chọn: ảnh sprite PNG/WebP hoặc Lottie JSON

dist/<id>/
├── skin.zip                     # gói nén cố định timestamp chứa skin.json, preview/, assets/
├── seekbar-light.webp           # ảnh preview tách riêng để cửa hàng hiển thị không cần tải gói
└── seekbar-dark.webp            # (skin dùng 1 ảnh preview sẽ tách ra một tệp seekbar.<đuôi>)
```

## Định dạng `skin.json`

Ví dụ:

```json
{
  "schema": 1,
  "id": "neon",
  "version": 2,
  "name": "Neon",
  "author": "hilody",
  "license": "CC0-1.0",
  "description": "Vạch dày, hồng sang xanh, phát sáng. Không có ảnh, chỉ khai báo.",
  "preview": {
    "seekbar": {
      "light": "preview/seekbar-light.webp",
      "dark": "preview/seekbar-dark.webp"
    }
  },
  "seekbar": {
    "track": { "kind": "bars", "density": "loose", "color": "grad", "rest": "outline" },
    "colors": { "primary": "#ff4fd8", "secondary": "#4fd8ff" },
    "glow": 8
  }
}
```

### Các khoá ở gốc

| Khoá | Bắt buộc | Quy tắc |
| :--- | :---: | :--- |
| `schema` | Có | Phải là `1`. |
| `id` | Có | `^[a-z0-9][a-z0-9_-]{0,63}$`, trùng tên thư mục và duy nhất trong toàn repo. |
| `version` | Có | Số nguyên `1..1.000.000` (tăng dần mỗi lần cập nhật). |
| `name` | Có | Một đoạn văn ngắn `1..40` điểm mã Unicode (không xuống dòng, không ký tự điều khiển, không khoảng trắng lặp). |
| `author` | Có | Một đoạn văn ngắn `1..40` điểm mã Unicode. |
| `license` | Có | Một đoạn văn ngắn `1..64` điểm mã Unicode (vd `CC0-1.0`). |
| `description` | Không | Một đoạn văn ngắn `0..200` điểm mã Unicode. |
| `preview` | Có | Đối tượng trỏ ảnh preview cho từng phần (`seekbar`: `{ "light": "...", "dark": "..." }` hoặc một chuỗi đường dẫn dùng chung cho cả hai theme). |
| `seekbar` | Có* | Khai báo giao diện thanh tua (*bắt buộc với skin thanh tua). |

> **Đơn vị đếm độ dài văn bản**: Độ dài của `name`, `author`, `license` và `description` được đếm theo **điểm mã Unicode** (Unicode code points — khớp `len()` trong Python và `runes.length` trong Dart).
>
> **Khoá lạ**: Ứng dụng Hilody bỏ qua các khoá không biết để skin viết cho bản mới vẫn mở được trên bản app cũ. Trong kho này, `tools/check.py` **báo lỗi với mọi khoá lạ** để phát hiện lỗi gõ nhầm trước khi phát hành.

### Cấu trúc khối `seekbar`

Màu sắc (`SkinColor`) chấp nhận vai trò màu của theme (`primary`, `secondary`, `tertiary`, `onSurface`, `onSurfaceVariant`) hoặc mã hex 6 ký tự `#rrggbb` (không có alpha).

#### Khoá gốc của `seekbar`

| Khoá | Bắt buộc | Quy tắc & mặc định |
| :--- | :---: | :--- |
| `track` | Có | Hình dạng và kiểu đường tua (xem bảng dưới). |
| `colors` | Không | `{ "primary"?: SkinColor, "secondary"?: SkinColor }` (bỏ trống sẽ lấy theo theme). |
| `baseline` | Không | Số `0.2..0.9` (mặc định `0.5`), vị trí đường gốc theo chiều cao khung 72 dp. |
| `glow` | Không | Số `0..16` (mặc định `0`), bán kính phát sáng. |
| `thumb` | Không | Con trỏ bằng ảnh sprite hoặc hoạt ảnh Lottie tại điểm phát. |
| `emitter` | Không | Bộ phát hạt hình ảnh từ điểm phát khi đang phát nhạc. |

#### `seekbar.track`

Bắt buộc có `kind`. Chỉ cho phép các khoá thuộc đúng `kind` đã chọn:

| `kind` | Khoá và giá trị hợp lệ |
| :--- | :--- |
| `bars`, `dots`, `line`, `mirror` | `density`: `loose` \| `mid` *(mặc định)* \| `dense`; `color`: `solid` *(mặc định)* \| `grad` \| `height`; `rest`: `dim` *(mặc định)* \| `outline` \| `hide` |
| `squig` | `amplitude`: `low` \| `mid` *(mặc định)* \| `high`; `wavelength`: `short` \| `mid` *(mặc định)* \| `long`; `motion`: `drift` *(mặc định)* \| `music` \| `still`; `thumb`: `bar` *(mặc định)* \| `dot` \| `none` |
| `strands` | `count`: số nguyên `2..4` *(mặc định `4`)*; `amplitude`: `low` \| `mid` *(mặc định)* \| `high`; `motion`: `drift` \| `music` *(mặc định)* \| `still`; `thumb`: `bar` *(mặc định)* \| `dot` \| `none`; `color`: `solid` *(mặc định)* \| `grad` \| `perStrand`; `pinch`: boolean *(mặc định `false`)* |
| `flat` | `thickness`: `thin` \| `mid` *(mặc định)* \| `thick`; `stroke`: `solid` *(mặc định)* \| `dots` \| `dashes`; `thumb`: `bar` *(mặc định)* \| `dot` \| `none`; `color`: `solid` *(mặc định)* \| `grad` |

#### `seekbar.thumb`

Khai báo **đúng một** trong hai khoá `image` (dải ảnh sprite) hoặc `lottie` (Lottie JSON):

- **Khoá chung**:
  - `size` *(bắt buộc)*: `[rộng, cao]` theo dp, mỗi chiều `4..32` (tối đa `32 × 32` dp để luôn vừa vùng lấn của thanh tua).
  - `anchor`: `[x, y]`, mỗi giá trị `0..1` (mặc định `[0.5, 0.5]`).
- **Sprite (`image`)**:
  - `image` *(bắt buộc)*: `assets/<tên>.png` hoặc `.webp` (`[A-Za-z0-9_.-]{1,64}`).
  - `frames`: số nguyên `1..64` (mặc định `1`); chiều rộng pixel của ảnh phải chia hết cho `frames`.
  - `fps`: số nguyên `1..30` (mặc định `12`).
  - `tint`: `SkinColor`.
  - `paused`: số nguyên `0..frames-1` (mặc định `0`).
- **Lottie (`lottie`)**:
  - `lottie` *(bắt buộc)*: `assets/<tên>.json` (≤ 256 KiB; kiểm tra theo danh sách cho phép nghiêm ngặt trong `tools/lottie_rules.py`: chỉ lớp shape/null, 1–20 lớp, ≤ 300 khung hình, `fr` 1–60, khung vẽ 1–1024, không expression, matte, effect, slot hay nét đứt).
  - `recolor`: `{ "<tênNhóm>": SkinColor }` (tối đa 8 tên nhóm, mỗi tên phải tồn tại dưới dạng `nm` của nhóm shape trong tệp Lottie).
  - `paused`: chỉ số khung hình (`0 <= paused < op - ip`) hoặc `"freeze"` (mặc định `0`).

#### `seekbar.emitter`

| Khoá | Bắt buộc | Quy tắc |
| :--- | :---: | :--- |
| `image` | Có | `assets/<tên>.png` hoặc `.webp`. |
| `size` | Có | `[rộng, cao]` theo dp: rộng `4..64`, cao `4..72`. |
| `rate` | Có | Số `0 < rate <= 20` hạt mỗi giây. |
| `life` | Có | `[min, max]` giây với `0 < min <= max <= 3`. |
| `velocity` | Có | `{ "x": [min, max], "y": [min, max] }` theo px/s, trong khoảng `-200..200`, `min <= max`. |
| `anchor` | Không | `[x, y]`, mỗi giá trị `0..1`. |
| `tint` | Không | `SkinColor`. |
| `spin` | Không | `[min, max]` độ/s trong khoảng `-720..720` (`min <= max`). |
| `fade` | Không | Boolean (`true` hoặc `false`). |

#### Giới hạn Gói & Tài nguyên

Mọi giới hạn dung lượng đều dùng **đơn vị nhị phân** (KiB = 1.024 byte, MiB = 1.048.576 byte):

- `skin.json`: ≤ 256 KiB (`262.144` byte), JSON UTF-8 hợp lệ, không lặp khoá.
- Tổng dung lượng giải nén ≤ 1 MiB (`1.048.576` byte); tệp `skin.zip` ≤ 1 MiB (`1.048.576` byte).
- Ảnh tài nguyên (`assets/*.png|webp`): PNG hoặc WebP tĩnh (đuôi tệp khớp dữ liệu ảnh; không cho phép APNG hay WebP động), ≤ 512 KiB (`524.288` byte), mỗi cạnh `1..2048` px.
- Không chứa tệp `.js` và không có tệp thừa không được `skin.json` tham chiếu.
- Tài liệu chi tiết về cách dựng và giới hạn phía app: [`docs/plugin-host-api.md#seekbar-plugins`](https://github.com/hilody/hilody/blob/dev/docs/plugin-host-api.md#seekbar-plugins) trong kho mã nguồn chính của Hilody (nhánh `dev`).

## Quy tắc Ảnh Preview

- Trong `preview.seekbar`, có thể khai báo đủ cả hai theme (`{ "light": "preview/seekbar-light.webp", "dark": "preview/seekbar-dark.webp" }`) hoặc **một chuỗi đường dẫn duy nhất** (vd `"preview/seekbar.webp"`) nếu skin chỉ có một bản màu dùng chung cho cả hai theme.
- Định dạng: WebP hoặc PNG tĩnh (đuôi tệp khớp phần đầu tệp; không cho phép ảnh động).
- Kích thước: **đúng `800 × 320` px** cho `seekbar` (và không vượt quá 2048 px mỗi cạnh).
- Dung lượng: **≤ 100 KiB (`102.400` byte)** mỗi ảnh (KiB nhị phân).
- Ảnh nằm ở cả hai nơi: trong `skin.zip` (để xem mục Skin đã cài khi mất mạng) và bản tách riêng tại `dist/<id>/` (cho danh sách Cửa hàng mà không cần tải gói). Với dạng một đường dẫn duy nhất, `tools/build.py` chỉ tách một tệp (`dist/<id>/seekbar.<đuôi>`) và gán cả `light` lẫn `dark` trong `skins.json` cùng trỏ tới tệp đó để ứng dụng luôn đọc một cấu trúc thống nhất.

## Hạn chế hiện tại (Known Gaps)

- **Ảnh preview tạm thời**: Các ảnh preview thanh tua hiện tại là bản tạm chụp từ bộ vẽ mockup trên web và sẽ được vẽ lại bằng chính bộ dựng của ứng dụng Hilody khi ứng dụng phát hành. Riêng 3 skin `*-strands` có bộ phát hạt (`firefly-strands`, `nebula-strands`, `sakura-strands`) hiện chưa hiện hạt trong ảnh preview tạm này.
- **Bộ kiểm thử quy tắc chuyên sâu**: `tools/test_tools.py` hiện phủ các kiểm tra cốt lõi về cấu trúc, preview, kiểm tra kiểu dữ liệu và tính tất định của bản đóng gói. Việc chuyển toàn bộ bộ ca thử hostile cho thanh tua và bộ fixture/giới hạn Lottie từ `hilody-plugins` sẽ được làm ở đợt sau.

## Kiểm tra, Đóng gói & Tự kiểm thử

Yêu cầu Python 3.10+ (chỉ dùng thư viện chuẩn):

```bash
python3 tools/check.py        # kiểm tra toàn bộ skin trong src/*/<id>/
python3 tools/build.py        # kiểm tra, đóng gói dist/<id>/skin.zip + preview và ghi skins.json
python3 tools/test_tools.py   # chạy bộ tự kiểm thử cho check.py và build.py
```

Script chuyển đổi một lần từ `hilody-plugins` (giữ lại để đối chiếu, có thể chạy lại an toàn):

```bash
python3 tools/import_from_plugins.py /path/to/hilody-plugins
```
