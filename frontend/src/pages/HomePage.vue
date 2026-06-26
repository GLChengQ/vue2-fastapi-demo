<template>
  <section class="panel">
    <h2>Vue 学习入口</h2>
    <p>
      这是一个教学型演示项目。你可以在这里看到 Vue 2 中最常见的使用方式：页面路由、组件拆分、双向绑定、事件派发和接口请求。
    </p>

    <div class="grid">
      <div class="card">
        <h3>组件</h3>
        <p>TaskForm、TaskList、TaskStats 分别负责表单、列表和统计。</p>
      </div>
      <div class="card">
        <h3>响应式</h3>
        <p>通过 data、computed 和 watch 组织前端状态。</p>
      </div>
      <div class="card">
        <h3>接口</h3>
        <p>通过 FastAPI 获取任务列表与任务变更。</p>
      </div>
    </div>
  </section>
</template>
