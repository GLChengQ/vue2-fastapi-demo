<template>
  <div id="app" class="app-shell">
    <header class="topbar">
      <div>
        <h1>Vue 2 + FastAPI 演示项目</h1>
        <p>用于学习组件拆分、路由、表单和接口调用。</p>
      </div>
      <nav class="nav">
        <router-link to="/">首页</router-link>
        <router-link to="/tasks">任务管理</router-link>
      </nav>
    </header>

    <main class="content">
      <router-view />
    </main>
  </div>
</template>
