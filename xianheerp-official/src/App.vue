<script setup>
import { computed, onMounted, onUnmounted, ref } from 'vue'
import SiteHeader from './components/SiteHeader.vue'
import HeroSection from './components/HeroSection.vue'
import {
  capabilities,
  cattleFlow,
  gallery,
  hardware,
  metrics,
  scenes,
  supplySteps,
  terminals
} from './data/site'

const year = new Date().getFullYear()
const activeTerminal = ref('pc')
const galleryTab = ref('pc')
const lightbox = ref(null)
const wechatOpen = ref(false)

const currentTerminal = computed(() => terminals.find((item) => item.key === activeTerminal.value) || terminals[0])
const currentGallery = computed(() => gallery[galleryTab.value] || [])

function openLightbox(item) {
  lightbox.value = item
}

function closeLightbox() {
  lightbox.value = null
}

function onKey(event) {
  if (event.key === 'Escape') closeLightbox()
}

onMounted(() => {
  const nodes = document.querySelectorAll('.reveal')
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible')
          io.unobserve(entry.target)
        }
      })
    },
    { threshold: 0.14 }
  )
  nodes.forEach((el) => io.observe(el))
  window.addEventListener('keydown', onKey)
})

onUnmounted(() => {
  window.removeEventListener('keydown', onKey)
})
</script>

<template>
  <div class="site">
    <SiteHeader />
    <HeroSection />

    <section class="metrics">
      <div class="wrap metrics-grid">
        <article v-for="item in metrics" :key="item.value" class="metric reveal">
          <strong>{{ item.value }}</strong>
          <span>{{ item.label }}</span>
        </article>
      </div>
    </section>

    <section id="product" class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="eyebrow">产品定位</p>
          <h2>不是通用商城后台，是生鲜总店和牛产业的经营系统</h2>
          <p>
            鲜合把总部集采、仓配到店、活牛生产和门店零售放在一条业务链上。办公室看报表，现场用手机和收银机干活。
          </p>
        </div>
        <div class="scene-grid">
          <article v-for="item in scenes" :key="item.title" class="scene-card reveal">
            <h3>{{ item.title }}</h3>
            <p>{{ item.desc }}</p>
          </article>
        </div>
      </div>
    </section>

    <section id="supply" class="section section-tint">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="eyebrow">集采配送</p>
          <h2>总店把货采进来，按分店需求配送到位</h2>
          <p>分店不用各自找货。需求汇总、采购入库、调拨配送、销售回传，总部当天就能看见各店库存和毛利。</p>
        </div>
        <div class="step-grid">
          <article v-for="item in supplySteps" :key="item.no" class="step-card reveal">
            <span>{{ item.no }}</span>
            <h3>{{ item.title }}</h3>
            <p>{{ item.desc }}</p>
          </article>
        </div>
        <div class="split-showcase reveal">
          <div>
            <h3>多门店一张网</h3>
            <p>总店、分店、市场档口统一建档。员工按门店授权，店长看本店，总部看全网。</p>
            <ul>
              <li>门店列表与经营单元独立核算</li>
              <li>零售订单可按来源门店追踪</li>
              <li>商品、库存、价格由总部统筹</li>
            </ul>
          </div>
          <img src="/screens/pc/pc-375.jpg" alt="多门店列表" />
        </div>
      </div>
    </section>

    <section id="cattle" class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="eyebrow">牛业务</p>
          <h2>从活牛进场，到分割出品和客户收货</h2>
          <p>这是鲜合现在已经在跑的牛业务：采购、过磅、看仓、送屠、分割、销售、收款，前后工序不断档。</p>
        </div>
        <div class="flow-grid">
          <article v-for="(item, index) in cattleFlow" :key="item.title" class="flow-card reveal">
            <em>{{ String(index + 1).padStart(2, '0') }}</em>
            <h3>{{ item.title }}</h3>
            <p>{{ item.desc }}</p>
          </article>
        </div>
        <div class="cattle-shots">
          <figure class="reveal">
            <img src="/screens/mobile/36739c06-110f-4985-96cc-6637d60a87fa.jpg" alt="客户收货" />
            <figcaption>客户收货：按背号核对活牛实收重量</figcaption>
          </figure>
          <figure class="reveal">
            <img src="/screens/pos/4fbccb76-8f47-478d-b1c2-c1dbe619697a.jpg" alt="分割工作台" />
            <figcaption>分割工作台：按部位称重，出品直接入库</figcaption>
          </figure>
          <figure class="reveal">
            <img src="/screens/pc/pc-370.jpg" alt="日屠宰情况" />
            <figcaption>日屠宰情况：公牛母牛、肉重、出肉率一张表</figcaption>
          </figure>
        </div>
      </div>
    </section>

    <section id="terminals" class="section section-dark">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="eyebrow">三端一体</p>
          <h2>总部用 PC，现场用手机，门店用 POS</h2>
          <p>同一套库存和单据，三种现场。不用再靠微信群对重量、对库存、对收款。</p>
        </div>
        <div class="terminal-tabs reveal">
          <button
            v-for="item in terminals"
            :key="item.key"
            type="button"
            :class="{ active: activeTerminal === item.key }"
            @click="activeTerminal = item.key"
          >
            {{ item.name }}
          </button>
        </div>
        <div class="terminal-panel reveal">
          <div>
            <h3>{{ currentTerminal.name }}</h3>
            <p>{{ currentTerminal.desc }}</p>
            <ul>
              <li v-for="point in currentTerminal.points" :key="point">{{ point }}</li>
            </ul>
          </div>
          <button class="shot-btn" type="button" :aria-label="`查看${currentTerminal.name}截屏`" @click="openLightbox({ src: currentTerminal.image, title: currentTerminal.name })">
            <img :src="currentTerminal.image" :alt="currentTerminal.name" />
          </button>
        </div>
      </div>
    </section>

    <section id="hardware" class="section section-tint">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="eyebrow">门店硬件</p>
          <h2>收银台连上顶尖收银机和首衡秤</h2>
          <p>
            鲜合 POS 面向生鲜柜台：称重、收银、打票在现场完成。下图为门店常用硬件示意，可对接顶尖收银机、首衡秤等设备，具体型号按门店配置。
          </p>
        </div>
        <div class="hardware-grid">
          <article v-for="item in hardware" :key="item.name" class="hardware-card reveal">
            <img :src="item.image" :alt="item.name" />
            <p class="hardware-role">{{ item.role }}</p>
            <h3>{{ item.name }}</h3>
            <p>{{ item.desc }}</p>
            <ul>
              <li v-for="point in item.points" :key="point">{{ point }}</li>
            </ul>
          </article>
        </div>
        <div class="hardware-note reveal">
          <div>
            <h3>称重读数直接进收银台</h3>
            <p>顶尖收银秤持续推送重量，首衡外置秤按现场协议取重。收银员直接使用秤上的实时重量完成称重收银。</p>
          </div>
          <button class="shot-btn" type="button" aria-label="查看 POS 称重收银截屏" @click="openLightbox({ src: '/screens/pos/e22d273d-fc02-473d-9f89-97a3e6b167c8.jpg', title: 'POS 称重收银' })">
            <img src="/screens/pos/e22d273d-fc02-473d-9f89-97a3e6b167c8.jpg" alt="POS 称重收银界面" />
          </button>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="eyebrow">经营能力</p>
          <h2>采购、库存、销售、财务，按生鲜和活畜的方式来管</h2>
        </div>
        <div class="cap-grid">
          <article v-for="item in capabilities" :key="item.title" class="cap-card reveal">
            <h3>{{ item.title }}</h3>
            <p>{{ item.desc }}</p>
          </article>
        </div>
      </div>
    </section>

    <section id="gallery" class="section section-tint">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="eyebrow">真实界面</p>
          <h2>系统已经在业务里跑，界面就是交付现场</h2>
          <p>下列截屏来自 PC、手机和 POS。公司名称、个人姓名、手机号、门店名称和地址已做脱敏处理。</p>
        </div>
        <div class="terminal-tabs reveal">
          <button type="button" :class="{ active: galleryTab === 'pc' }" @click="galleryTab = 'pc'">PC 端</button>
          <button type="button" :class="{ active: galleryTab === 'mobile' }" @click="galleryTab = 'mobile'">手机端</button>
          <button type="button" :class="{ active: galleryTab === 'pos' }" @click="galleryTab = 'pos'">POS 收银端</button>
        </div>
        <div class="gallery-grid" :class="`is-${galleryTab}`">
          <button
            v-for="item in currentGallery"
            :key="item.src"
            class="gallery-card"
            type="button"
            @click="openLightbox(item)"
          >
            <img :src="item.src" :alt="item.title" />
            <span>{{ item.title }}</span>
          </button>
        </div>
      </div>
    </section>

    <section id="contact" class="section">
      <div class="wrap contact-grid">
        <div class="reveal">
          <p class="eyebrow">联系我们</p>
          <h2>把总店集采、分店配送和牛业务放到一套系统里</h2>
          <p class="contact-lead">
            微信扫码添加，说明门店数量和业务类型。我们按你的总店、分店或牛业务现场安排演示。
          </p>
        </div>
        <div class="contact-card reveal">
          <div class="wechat-box">
            <img src="/contact/wechat.jpg" alt="鲜合 ERP 微信二维码" width="220" height="224" />
            <div>
              <strong>微信扫码添加</strong>
              <p>打开微信扫一扫，添加后即可预约演示。</p>
            </div>
          </div>
          <dl>
            <div>
              <dt>产品</dt>
              <dd>鲜合 ERP</dd>
            </div>
            <div>
              <dt>公司</dt>
              <dd>鲜合科技</dd>
            </div>
            <div>
              <dt>官网</dt>
              <dd>www.xianheerp.cn</dd>
            </div>
            <div>
              <dt>适用对象</dt>
              <dd>生鲜连锁总店、分店网络、牛羊肉批发与屠宰分割门店</dd>
            </div>
          </dl>
        </div>
      </div>
    </section>

    <footer class="footer">
      <div class="wrap footer-inner">
        <div class="footer-brand">
          <img src="/brand/logo.png" alt="" />
          <div>
            <strong>鲜合 ERP</strong>
            <p></p>
          </div>
        </div>
        <div class="footer-meta">
          <span>© {{ year }} 鲜合 版权所有</span>
          <a href="#contact">微信咨询</a>
          <a href="https://beian.miit.gov.cn/" target="_blank" rel="noopener noreferrer">粤ICP备20261220号</a>
        </div>
      </div>
    </footer>

    <div class="wechat-float">
      <div v-if="wechatOpen" class="wechat-panel">
        <img src="/contact/wechat.jpg" alt="鲜合 ERP 微信二维码" width="180" height="184" />
        <p>微信扫码添加</p>
      </div>
      <button class="wechat-fab" type="button" :aria-expanded="wechatOpen" @click="wechatOpen = !wechatOpen">
        {{ wechatOpen ? '关闭' : '微信咨询' }}
      </button>
    </div>

    <div v-if="lightbox" class="lightbox" @click.self="closeLightbox">
      <button class="lightbox-close" type="button" @click="closeLightbox">关闭</button>
      <img :src="lightbox.src" :alt="lightbox.title" />
      <p>{{ lightbox.title }}</p>
    </div>
  </div>
</template>
