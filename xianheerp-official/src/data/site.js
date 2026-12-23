export const navItems = [
  { href: '#product', label: '产品' },
  { href: '#supply', label: '集采配送' },
  { href: '#cattle', label: '牛业务' },
  { href: '#terminals', label: '三端一体' },
  { href: '#hardware', label: '门店硬件' },
  { href: '#gallery', label: '真实界面' },
  { href: '#contact', label: '联系我们' }
]

export const metrics = [
  { value: '总店', label: '统一集采、统一定价、统一仓配' },
  { value: '分店', label: '按要货入库、门店销售、独立核算' },
  { value: '活牛', label: '批次、背号、看仓、送屠全程可追' },
  { value: '三端', label: 'PC 后台、手机作业、POS 收银同步' }
]

export const terminals = [
  {
    key: 'pc',
    name: 'PC 管理端',
    desc: '给总部、财务和仓配使用。采购、库存、销售、毛利、应收应付都在一张经营视图里。',
    image: '/screens/pc/pc-369.jpg',
    points: ['经营工作台', '采购销售单据', '毛利与往来账', '门店与权限']
  },
  {
    key: 'mobile',
    name: '手机作业端',
    desc: '给采购、仓管、收货和现场人员使用。出门也能开单、看仓、收货、跟送屠进度。',
    image: '/screens/mobile/d739d089-6423-4e4a-bd8c-1b8dbc470c6f.jpg',
    points: ['采购订单', '客户收货', '看仓选牛', '送屠跟踪']
  },
  {
    key: 'pos',
    name: 'POS 收银端',
    desc: '给门店现场使用。称重收银、分割入库、订单履约和交接班，直接连上总部库存。可对接顶尖收银机、首衡秤等常用门店设备。',
    image: '/screens/pos/e22d273d-fc02-473d-9f89-97a3e6b167c8.jpg',
    points: ['称重收银', '分割工作台', '订单管理', '钱箱交接']
  }
]

export const supplySteps = [
  { no: '01', title: '分店报需求', desc: '各门店提交要货，总部按品类、规格和到货节奏汇总。' },
  { no: '02', title: '总店统一集采', desc: '采购订单、供应商、到岸成本和活牛批次由总店一次管住。' },
  { no: '03', title: '仓配到店', desc: '入库、调拨、配送单把货从总仓送到分店，库存即时可见。' },
  { no: '04', title: '门店销售回传', desc: '分店收银、批发和客户收货回写总部，毛利与往来当天能对上。' }
]

export const cattleFlow = [
  { title: '活牛采购', desc: '按品种、头数、车牌和司机建采购单，审核后进入收货。' },
  { title: '过磅收货', desc: '逐头过磅，背号、重量、金额自动带出入库。' },
  { title: '看仓在栏', desc: '按仓库、批次、公牛母牛查看活牛，支持选栏或点名出库。' },
  { title: '送屠宰', desc: '运输中、已进场、已屠宰状态清楚，临时栏号可改正式耳标。' },
  { title: '分割出品', desc: '按部位称重分割，白条到部位肉一次入账。' },
  { title: '批零收银', desc: '活牛、白条、部位肉都能卖。顶尖收银机、首衡秤读数进收银台，库存与总部同步。' }
]

export const capabilities = [
  { title: '多门店经营', desc: '总店、分店、档口、市场门店统一建档，角色按门店授权。' },
  { title: '商品与价格', desc: '生鲜、活畜、部位肉分类管理，支持称重商品和门店售价。' },
  { title: '采购到入库', desc: '采购订单、进货、收货、入库一条链，数量金额可追溯。' },
  { title: '库存与调拨', desc: '多仓库存、出入库明细、批次库存，总店到分店调得清。' },
  { title: '销售与毛利', desc: '销售订单、出库、毛利表按门店、品种、存货核算。' },
  { title: '往来收款', desc: '应收明细、收款单、账户余额，客户账当天能核。' },
  { title: '零售订单', desc: '收银台订单、来源门店、支付状态集中查询。' },
  { title: '流程审批', desc: '采购、销售单据可走审批，关键节点留痕。' }
]

export const scenes = [
  {
    title: '生鲜连锁总店',
    desc: '总部集采、统仓统配，分店只负责要货、收货和销售。适合社区生鲜、菜市档口和直营门店网络。'
  },
  {
    title: '牛羊肉批发配送',
    desc: '活牛、白条、部位肉按客户配送，收货确认、应收和毛利闭环，适合批发档口和团膳客户。'
  },
  {
    title: '屠宰分割一体',
    desc: '从在栏活牛到送屠、分割、出品入库，现场用手机和 POS 作业，办公室用 PC 看结果。'
  },
  {
    title: '门店零售收银',
    desc: '称重商品、挂单、结算、打印小票和交接班。收银台可连顶尖收银机和首衡秤，门店卖出去的每一笔都能回到总部账上。'
  }
]

export const hardware = [
  {
    name: '顶尖收银机',
    role: '称重收银一体',
    image: '/hardware/aclas-pos.svg',
    desc: '门店收银台常用的双屏收银秤。操作员看收银界面，顾客看金额，秤盘重量直接进鲜合 POS，不用手抄斤两。',
    points: ['连续读取称重', '称重条码可识别', '适合柜台零售']
  },
  {
    name: '首衡秤',
    role: '台秤与方形收银屏',
    image: '/hardware/shouheng-scale.svg',
    desc: '档口和分割台常用的首衡电子秤。外置秤读数进收银台，方形低分屏也能跑鲜合 POS，静止后仍保持连接。',
    points: ['外置秤称重', '方形收银屏', '分割台可用']
  },
  {
    name: '标签与小票',
    role: '首衡标签机等门店打印',
    image: '/hardware/label-printer.svg',
    desc: '称完即打标签或小票。鲜合 POS 可按门店打印机出纸，分割出品和零售结算都能留下可核对的凭证。',
    points: ['称重标签', '零售小票', '交接班留痕']
  }
]

export const gallery = {
  pc: [
    { src: '/screens/pc/pc-369.jpg', title: '经营工作台' },
    { src: '/screens/pc/pc-383.jpg', title: '采购订单' },
    { src: '/screens/pc/pc-385.jpg', title: '采购入库' },
    { src: '/screens/pc/pc-390.jpg', title: '送屠宰' },
    { src: '/screens/pc/pc-386.jpg', title: '销售订单' },
    { src: '/screens/pc/pc-374.jpg', title: '销售毛利' },
    { src: '/screens/pc/pc-375.jpg', title: '多门店' },
    { src: '/screens/pc/pc-392.jpg', title: '应收明细' },
    { src: '/screens/pc/pc-370.jpg', title: '日屠宰情况' },
    { src: '/screens/pc/pc-397.jpg', title: '业务流程' }
  ],
  mobile: [
    { src: '/screens/mobile/d739d089-6423-4e4a-bd8c-1b8dbc470c6f.jpg', title: '采购工作台' },
    { src: '/screens/mobile/83845e92-f6fc-441d-b30a-45ce918b451d.jpg', title: '采购订单' },
    { src: '/screens/mobile/36739c06-110f-4985-96cc-6637d60a87fa.jpg', title: '客户收货' },
    { src: '/screens/mobile/189034ea-0ee1-4d67-ba74-d5f48640b638.jpg', title: '看仓选牛' },
    { src: '/screens/mobile/e5d83870-927a-4da2-a8bc-29a965861161.jpg', title: '送屠宰历史' }
  ],
  pos: [
    { src: '/screens/pos/e22d273d-fc02-473d-9f89-97a3e6b167c8.jpg', title: '称重收银' },
    { src: '/screens/pos/4fbccb76-8f47-478d-b1c2-c1dbe619697a.jpg', title: '分割入库' },
    { src: '/screens/pos/aa43dbc5-0bb7-451c-a566-a76c7f961183.jpg', title: '订单管理' },
    { src: '/screens/pos/18e9fef5-fe7a-4f30-b4b3-aa3e35900fa7.jpg', title: '门店工作台' }
  ]
}
