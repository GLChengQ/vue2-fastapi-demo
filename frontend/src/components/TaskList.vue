<template>
  <div class="list">
    <article v-for="task in tasks" :key="task.id" class="task-item">
      <div>
        <h4 :class="{ done: task.is_done }">{{ task.title }}</h4>
        <p>{{ task.description || '暂无描述' }}</p>
      </div>
      <div class="task-actions">
        <button type="button" @click="$emit('toggle', task)">{{ task.is_done ? '标记未完成' : '标记完成' }}</button>
        <button type="button" class="secondary" @click="$emit('edit', task)">编辑</button>
        <button type="button" class="danger" @click="$emit('remove', task)">删除</button>
      </div>
    </article>
  </div>
</template>

<script>
export default {
  name: 'TaskList',
  props: {
    tasks: {
      type: Array,
      default: () => [],
    },
  },
};
</script>
