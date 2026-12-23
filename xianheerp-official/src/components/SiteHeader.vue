<script setup>
import { onMounted, onUnmounted, ref } from 'vue'
import { navItems } from '../data/site'

const scrolled = ref(false)
const open = ref(false)

function onScroll() {
  scrolled.value = window.scrollY > 12
}

function close() {
  open.value = false
}

onMounted(() => {
  onScroll()
  window.addEventListener('scroll', onScroll, { passive: true })
})

onUnmounted(() => {
  window.removeEventListener('scroll', onScroll)
})
</script>

<template>
  <header class="header" :class="{ 'is-scrolled': scrolled, 'is-open': open }">
    <div class="header-inner">
      <a class="brand" href="#top" @click="close">
        <img src="/brand/logo.png" alt="鲜合" />
        <span>
          <strong>鲜合 ERP</strong>
          <em>生鲜集采配送</em>
        </span>
      </a>

      <nav class="nav" aria-label="页面导航">
        <a v-for="item in navItems" :key="item.href" :href="item.href">{{ item.label }}</a>
      </nav>

      <div class="header-actions">
        <a class="btn btn-primary" href="#contact">微信咨询</a>
        <button class="menu-btn" type="button" :aria-expanded="open" aria-label="打开导航" @click="open = !open">
          <span /><span /><span />
        </button>
      </div>
    </div>

    <div v-if="open" class="mobile-nav">
      <a v-for="item in navItems" :key="item.href" :href="item.href" @click="close">{{ item.label }}</a>
      <a class="btn btn-primary" href="#contact" @click="close">微信咨询</a>
    </div>
  </header>
</template>
