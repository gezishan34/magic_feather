<template>
  <div class="container">
    <router-view></router-view>
  </div>
</template>

<script setup lang="ts">

</script>

<style scoped>
/* 登录页面容器 */
.container {
  box-sizing: border-box;
  width: 100vw;
  height: 100vh;
  background: linear-gradient(135deg, #8a85d8 0%, #5485f0 50%, #9fd646 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}
</style>