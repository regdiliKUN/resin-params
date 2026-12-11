/* 界面三语：简体中文 / English / 日本語
   存储里的值（结果、状态、失败原因、参数档内容）一律保持中文，只在显示时翻译。 */
const UI = {
zh: {
  app_name:'树脂参数库', nav_q:'查询推荐', nav_log:'记录打印', nav_h:'打印历史', nav_s:'支撑参数', nav_e:'ELEGOO 官方表',
  prints_cnt:'打印记录', open_data:'打开数据文件夹', lang_label:'语言',
  q_title:'查询推荐', q_sub:'按机器 + 树脂找参数，附带你的历史打印结果',
  f_machine:'机器', f_resin:'树脂', f_layer:'层厚', all:'全部', f_color:'颜色', ph_color:'可空，如 黑', btn_query:'查询',
  lg_sliced:'在你导出的切片文件里用过（不等于打印成功）', lg_official:'机器规格或厂商表', lg_unver:'只来自指南推算/转述',
  log_title:'记录打印', log_sub:'选切片文件可自动读出参数', slice_file:'切片文件', pp1m_path:'.pp1m 路径', ph_pp1m:'G:\\模型.pp1m',
  btn_pick:'选择文件…', btn_parse:'读取参数', print_info:'打印信息', f_date:'日期', f_profile:'参数档',
  auto_match:'自动匹配（按机器 / 树脂 / 层厚 / 颜色）', f_model:'模型 / 件名', ph_lc:'灰 / 白 / 黑…', f_temp:'室温 ℃',
  f_lh:'层厚 mm', f_exp:'正常曝光 s', f_bot:'底层曝光 s', f_result:'结果', reasons_label:'失败原因（可多选）',
  f_note:'备注', ph_note:'比如：左手支撑断了，第 300 层附近', f_photos:'照片', btn_add_photo:'添加照片…',
  ph_photo:'或粘贴图片路径后回车', btn_save:'保存记录', btn_clear:'清空',
  h_title:'打印历史', f_search:'搜索', ph_search:'模型 / 备注 / 原因',
  s_title:'支撑参数', s_sub:'两套预设：常规件 / 细节件',
  e_title:'ELEGOO 官方参数表', e_sub:'2026-10-15 版，2998 行；没有 P1 Max，作同类机型参考', e_machine:'机型', ph_em:'如 Saturn 4',
  e_hint:'速度 mm/min；“3+4” 表示两段抬升距离',
  th_param:'参数', th_value:'值', th_status:'状态', th_note:'说明 / 其他来源', alt_src:'另一来源：', src:'来源：', alt_short:'另：{v}（{s}）',
  no_rec:'还没有记录', th_date:'日期', th_result:'结果', th_model:'模型', th_params:'参数', th_reason:'原因 / 备注', th_photo:'照片',
  exp_short:'曝光', bot_short:'底', del:'删除',
  no_match:'没有匹配的本地参数档。下面是 ELEGOO 官方表里的同树脂参考。',
  tab_hist:'打印 {n} 次 · 成功 {ok}', tab_none:'尚无打印记录', verify:'打印验证', verify_sub:'成功 / 总次数',
  tile_lh:'层厚', tile_exp:'正常曝光', tile_bot:'底层曝光', tile_tr:'过渡层', tile_lift:'普通层抬升（近膜）', tile_anti:'抗锯齿',
  hist_ref:'历史参考', n_items:'{n} 项', rec_of_profile:'这套参数的打印记录', n_recs:'{n} 条',
  calib:'首次上机校准', def_sup:'默认支撑', def_sup_qq:'qq大哥支撑（常规件）；面部等细节件可用毛细支撑', view_sup:'查看支撑参数 →',
  ts:'常见问题对照', unreadable:'读不了的资料',
  eg_same:'ELEGOO 官方表：同树脂其他机型', eg_groups:'{n} 组，仅参考',
  eth_machine:'机型', eth_resin:'树脂', eth_color:'颜色', eth_bot:'底层 s', eth_exp:'曝光 s', eth_lh:'层厚', eth_lift:'抬升 mm',
  eth_ls:'抬升速度', eth_rs:'回程速度', eth_rest:'停顿 s', e_rows:'{n} 行', e_limit:'（只显示前 500 行，请缩小筛选）',
  not_found:'找不到文件：', need_path:'先填切片文件路径',
  p_machine:'机器', p_lc:'层厚 / 层数', p_layers:'{lh} mm · {n} 层', p_exp:'曝光 / 底层', p_anti:'抗锯齿 / 过渡层',
  p_time:'预计时间', p_hm:'{h} 小时 {m} 分', p_vol:'体积', p_preset:'树脂预设',
  parsed_ok:'已读取切片参数', parse_fail:'读取失败：', need_reason:'失败记录请至少选一个原因或写备注',
  saved:'已保存记录 #{id}', save_fail:'保存失败：', h_sum:'共 {n} 次，成功 {ok} 次（{pct}%）',
  h_empty:'还没有打印记录', h_first:'记录第一次打印', del_confirm:'删除记录 #{id}？此操作不能撤销。',
  hint_last_ok:'最近一次成功（{date}，{model}）：曝光 {exp} s，底层 {bot} s，层厚 {lh} mm',
  hint_exp_diff:'注意：推荐档曝光是 {cur} s，而你最近成功用的是 {last} s，优先参考成功值',
  hint_fail:'历史失败「{reason}」×{n}', hint_fix:' → 建议：{fix}',
  hint_none:'尚无打印记录：这套参数还没有打印验证，先打曝光测试卡',
},
en: {
  app_name:'Resin Params', nav_q:'Lookup', nav_log:'Log a print', nav_h:'History', nav_s:'Supports', nav_e:'ELEGOO table',
  prints_cnt:'Prints logged', open_data:'Open data folder', lang_label:'Language',
  q_title:'Lookup', q_sub:'Find settings by printer + resin, with your own print history',
  f_machine:'Printer', f_resin:'Resin', f_layer:'Layer height', all:'All', f_color:'Colour', ph_color:'optional, e.g. black', btn_query:'Search',
  lg_sliced:'used in a slice file you exported (not the same as a successful print)', lg_official:'printer spec or vendor table', lg_unver:'only from a guide or a conversion',
  log_title:'Log a print', log_sub:'Pick a slice file to read its settings automatically', slice_file:'Slice file', pp1m_path:'.pp1m path', ph_pp1m:'D:\\model.pp1m',
  btn_pick:'Choose file…', btn_parse:'Read settings', print_info:'Print details', f_date:'Date', f_profile:'Profile',
  auto_match:'Auto-match (printer / resin / layer height / colour)', f_model:'Model / part', ph_lc:'grey / white / black…', f_temp:'Room temp ℃',
  f_lh:'Layer height mm', f_exp:'Normal exposure s', f_bot:'Bottom exposure s', f_result:'Result', reasons_label:'Failure reasons (select any)',
  f_note:'Notes', ph_note:'e.g. left hand support broke around layer 300', f_photos:'Photos', btn_add_photo:'Add photos…',
  ph_photo:'or paste an image path and press Enter', btn_save:'Save', btn_clear:'Clear',
  h_title:'Print history', f_search:'Search', ph_search:'model / notes / reasons',
  s_title:'Support settings', s_sub:'Two presets: regular parts / fine details',
  e_title:'ELEGOO official settings table', e_sub:'2026-10-15 edition, 2,998 rows; no P1 Max, use as a reference for similar printers', e_machine:'Printer', ph_em:'e.g. Saturn 4',
  e_hint:'Speeds in mm/min; "3+4" means two-stage lift distances',
  th_param:'Parameter', th_value:'Value', th_status:'Status', th_note:'Notes / other sources', alt_src:'Other source: ', src:'Source: ', alt_short:'Also: {v} ({s})',
  no_rec:'No records yet', th_date:'Date', th_result:'Result', th_model:'Model', th_params:'Settings', th_reason:'Reasons / notes', th_photo:'Photos',
  exp_short:'exp', bot_short:'bottom', del:'Delete',
  no_match:'No local profile matches. Below are ELEGOO official values for the same resin.',
  tab_hist:'{n} prints · {ok} successful', tab_none:'No prints yet', verify:'Print-verified', verify_sub:'successful / total',
  tile_lh:'Layer height', tile_exp:'Normal exposure', tile_bot:'Bottom exposure', tile_tr:'Transition', tile_lift:'Normal lift (near film)', tile_anti:'Anti-aliasing',
  hist_ref:'From your history', n_items:'{n} items', rec_of_profile:'Prints with this profile', n_recs:'{n}',
  calib:'First-time calibration', def_sup:'Default supports', def_sup_qq:'qq大哥 supports (regular parts); use the 毛细支撑 capillary preset for faces and fine details', view_sup:'View support settings →',
  ts:'Troubleshooting', unreadable:'Sources that could not be read',
  eg_same:'ELEGOO official table: same resin on other printers', eg_groups:'{n} groups, reference only',
  eth_machine:'Printer', eth_resin:'Resin', eth_color:'Colour', eth_bot:'Bottom s', eth_exp:'Exposure s', eth_lh:'Layer', eth_lift:'Lift mm',
  eth_ls:'Lift speed', eth_rs:'Retract speed', eth_rest:'Rest s', e_rows:'{n} rows', e_limit:' (showing the first 500, narrow the filter)',
  not_found:'File not found: ', need_path:'Enter the slice file path first',
  p_machine:'Printer', p_lc:'Layer height / layers', p_layers:'{lh} mm · {n} layers', p_exp:'Exposure / bottom', p_anti:'Anti-aliasing / transition',
  p_time:'Estimated time', p_hm:'{h} h {m} min', p_vol:'Volume', p_preset:'Resin preset',
  parsed_ok:'Slice settings read', parse_fail:'Could not read: ', need_reason:'For a failed print, pick at least one reason or write a note',
  saved:'Saved record #{id}', save_fail:'Could not save: ', h_sum:'{n} prints, {ok} successful ({pct}%)',
  h_empty:'No prints logged yet', h_first:'Log your first print', del_confirm:'Delete record #{id}? This cannot be undone.',
  hint_last_ok:'Last success ({date}, {model}): exposure {exp} s, bottom {bot} s, layer {lh} mm',
  hint_exp_diff:'Note: the profile says {cur} s exposure, but your last success used {last} s. Prefer the value that worked',
  hint_fail:'Past failure "{reason}" ×{n}', hint_fix:' → try: {fix}',
  hint_none:'No prints yet: this profile has not been print-verified. Print an exposure test first',
},
ja: {
  app_name:'樹脂パラメータ帳', nav_q:'検索', nav_log:'造形を記録', nav_h:'造形履歴', nav_s:'サポート設定', nav_e:'ELEGOO 公式表',
  prints_cnt:'造形記録', open_data:'データフォルダーを開く', lang_label:'言語',
  q_title:'検索', q_sub:'プリンター＋レジンで設定を探し、自分の造形履歴も表示',
  f_machine:'プリンター', f_resin:'レジン', f_layer:'積層ピッチ', all:'すべて', f_color:'色', ph_color:'任意（例：黒）', btn_query:'検索',
  lg_sliced:'書き出したスライスファイルで使用（造形成功とは別）', lg_official:'機種仕様またはメーカー表', lg_unver:'ガイドの推定・転記のみ',
  log_title:'造形を記録', log_sub:'スライスファイルを選ぶと設定を自動で読み込みます', slice_file:'スライスファイル', pp1m_path:'.pp1m のパス', ph_pp1m:'D:\\モデル.pp1m',
  btn_pick:'ファイルを選択…', btn_parse:'設定を読み込む', print_info:'造形情報', f_date:'日付', f_profile:'プロファイル',
  auto_match:'自動判定（プリンター / レジン / 積層ピッチ / 色）', f_model:'モデル / パーツ名', ph_lc:'グレー / 白 / 黒…', f_temp:'室温 ℃',
  f_lh:'積層ピッチ mm', f_exp:'通常露光 秒', f_bot:'ボトム露光 秒', f_result:'結果', reasons_label:'失敗理由（複数選択可）',
  f_note:'メモ', ph_note:'例：左手のサポートが 300 層あたりで折れた', f_photos:'写真', btn_add_photo:'写真を追加…',
  ph_photo:'または画像のパスを貼り付けて Enter', btn_save:'記録を保存', btn_clear:'クリア',
  h_title:'造形履歴', f_search:'検索', ph_search:'モデル / メモ / 理由',
  s_title:'サポート設定', s_sub:'2 つのプリセット：通常パーツ / 精細パーツ',
  e_title:'ELEGOO 公式設定表', e_sub:'2026-10-15 版、2,998 行。P1 Max はなく、類似機種の参考に', e_machine:'機種', ph_em:'例：Saturn 4',
  e_hint:'速度は mm/min。「3+4」は 2 段の上昇距離',
  th_param:'パラメータ', th_value:'値', th_status:'状態', th_note:'説明 / 他の出典', alt_src:'他の出典：', src:'出典：', alt_short:'他：{v}（{s}）',
  no_rec:'記録はまだありません', th_date:'日付', th_result:'結果', th_model:'モデル', th_params:'設定', th_reason:'理由 / メモ', th_photo:'写真',
  exp_short:'露光', bot_short:'ボトム', del:'削除',
  no_match:'一致するローカルプロファイルがありません。以下は ELEGOO 公式表の同じレジンの参考値です。',
  tab_hist:'造形 {n} 回 · 成功 {ok}', tab_none:'造形記録なし', verify:'造形での検証', verify_sub:'成功 / 合計',
  tile_lh:'積層ピッチ', tile_exp:'通常露光', tile_bot:'ボトム露光', tile_tr:'移行層', tile_lift:'通常層上昇（フィルム近く）', tile_anti:'アンチエイリアス',
  hist_ref:'履歴からの参考', n_items:'{n} 項目', rec_of_profile:'このプロファイルの造形記録', n_recs:'{n} 件',
  calib:'初回キャリブレーション', def_sup:'デフォルトのサポート', def_sup_qq:'qq大哥 サポート（通常パーツ）。顔などの精細パーツは 毛细支撑（毛細サポート）を', view_sup:'サポート設定を見る →',
  ts:'トラブル対処表', unreadable:'読み込めなかった資料',
  eg_same:'ELEGOO 公式表：同じレジンの他機種', eg_groups:'{n} 組、参考のみ',
  eth_machine:'機種', eth_resin:'レジン', eth_color:'色', eth_bot:'ボトム 秒', eth_exp:'露光 秒', eth_lh:'積層', eth_lift:'上昇 mm',
  eth_ls:'上昇速度', eth_rs:'戻り速度', eth_rest:'待ち 秒', e_rows:'{n} 行', e_limit:'（先頭 500 行のみ表示。条件を絞ってください）',
  not_found:'ファイルが見つかりません：', need_path:'先にスライスファイルのパスを入力してください',
  p_machine:'プリンター', p_lc:'積層ピッチ / 層数', p_layers:'{lh} mm · {n} 層', p_exp:'露光 / ボトム', p_anti:'アンチエイリアス / 移行層',
  p_time:'予想時間', p_hm:'{h} 時間 {m} 分', p_vol:'体積', p_preset:'レジンプリセット',
  parsed_ok:'スライス設定を読み込みました', parse_fail:'読み込み失敗：', need_reason:'失敗の記録には理由を 1 つ以上選ぶかメモを書いてください',
  saved:'記録 #{id} を保存しました', save_fail:'保存失敗：', h_sum:'全 {n} 回、成功 {ok} 回（{pct}%）',
  h_empty:'造形記録はまだありません', h_first:'最初の造形を記録', del_confirm:'記録 #{id} を削除しますか？元に戻せません。',
  hint_last_ok:'直近の成功（{date}、{model}）：露光 {exp} 秒、ボトム {bot} 秒、積層 {lh} mm',
  hint_exp_diff:'注意：プロファイルの露光は {cur} 秒ですが、直近の成功は {last} 秒。成功した値を優先してください',
  hint_fail:'過去の失敗「{reason}」×{n}', hint_fix:' → 対処：{fix}',
  hint_none:'造形記録なし：このプロファイルはまだ造形で検証されていません。まず露光テストを',
},
};

/* 存储值（中文）→ 显示文字 */
const VAL = {
  en: {'成功':'Success','部分失败':'Partial','失败':'Failed','已用于切片':'Used in a slice','厂商官方':'Vendor official','未验证':'Unverified',
       '掉板':'Fell off plate','粘离型膜':'Stuck to film','细节发胖/孔变小':'Details bloated / holes shrank','细柱断/支撑断':'Thin pillars / supports broke',
       '层纹开裂':'Layer cracks','支撑脱落':'Supports detached','底筏翘边':'Raft lifted','桩孔太紧':'Peg holes too tight','桩孔太松':'Peg holes too loose',
       '内部积液/空腔开裂':'Resin trapped / hollow cracked','曝光不足/缺件':'Under-exposed / missing parts','其他':'Other'},
  ja: {'成功':'成功','部分失败':'一部失敗','失败':'失敗','已用于切片':'スライスで使用済み','厂商官方':'メーカー公式','未验证':'未検証',
       '掉板':'プレートから剥離','粘离型膜':'フィルムに貼り付き','细节发胖/孔变小':'ディテールが太る/穴が縮む','细柱断/支撑断':'細い柱/サポートが折れる',
       '层纹开裂':'積層割れ','支撑脱落':'サポートが外れる','底筏翘边':'ラフトの反り','桩孔太紧':'ペグ穴がきつい','桩孔太松':'ペグ穴がゆるい',
       '内部积液/空腔开裂':'内部のレジン溜まり/空洞割れ','曝光不足/缺件':'露光不足/欠け','其他':'その他'},
};

const LANGS = [['zh','简体中文'],['en','English'],['ja','日本語']];
let LANG = (() => {
  const s = localStorage.getItem('lang'); if (UI[s]) return s;
  const n = (navigator.language || 'zh').toLowerCase();
  return n.startsWith('zh') ? 'zh' : n.startsWith('ja') ? 'ja' : 'en';
})();
let DATA_I18N = {};

/* 界面文字：t('key', {变量}) */
function t(k, v) {
  let s = (UI[LANG] && UI[LANG][k]) ?? UI.zh[k] ?? k;
  if (v) s = s.replace(/\{(\w+)\}/g, (m, x) => v[x] ?? '');
  return s;
}
/* 数据文字：中文原文 → 当前语言（查不到就原样显示） */
function tr(s) {
  if (LANG === 'zh' || s == null) return s;
  const str = String(s);
  return (VAL[LANG] && VAL[LANG][str]) || (DATA_I18N[str] && DATA_I18N[str][LANG]) || str;
}
/* 反查：用户在英/日界面输入的颜色等 → 中文原文（用于匹配存储的数据） */
function untr(s) {
  if (LANG === 'zh' || !s) return s;
  const q = String(s).trim().toLowerCase();
  for (const [zh, m] of Object.entries(DATA_I18N)) if (m[LANG] && m[LANG].toLowerCase() === q) return zh;
  for (const [zh, v] of Object.entries(VAL[LANG] || {})) if (v.toLowerCase() === q) return zh;
  return s;
}
/* 静态元素：data-i18n（文字）、data-i18n-ph（占位符） */
function applyStatic() {
  document.documentElement.lang = LANG === 'zh' ? 'zh-CN' : LANG;
  document.title = t('app_name');
  document.querySelectorAll('[data-i18n]').forEach(e => e.textContent = t(e.dataset.i18n));
  document.querySelectorAll('[data-i18n-ph]').forEach(e => e.placeholder = t(e.dataset.i18nPh));
  document.querySelectorAll('[data-val]').forEach(e => e.textContent = tr(e.dataset.val));
}
