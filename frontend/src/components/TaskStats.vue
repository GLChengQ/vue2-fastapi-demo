<template>
  <div class="stats">
    <span>总数：{{ total }}</span>
    <span>已完成：{{ done }}</span>
    <span>未完成：{{ pending }}</span>
  </div>
</template>

<script>
export default {
  name: 'TaskStats',
  props: {
    tasks: {
      type: Array,
      default: () => [],
    },
  },
  computed: {
    total() {
      return this.tasks.length;
    },
    done() {
      return this.tasks.filter(task => task.is_done).length;
    },
    pending() {
      return this.total - this.done;
    },
  },
};
</script>
