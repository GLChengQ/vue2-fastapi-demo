<template>
  <form class="form" @submit.prevent="submit">
    <h3>{{ editingTask ? '编辑任务' : '新建任务' }}</h3>

    <label>
      标题
      <input v-model.trim="form.title" type="text" placeholder="请输入标题" />
    </label>

    <label>
      描述
      <textarea v-model.trim="form.description" rows="4" placeholder="补充说明"></textarea>
    </label>

    <label class="checkbox">
      <input v-model="form.is_done" type="checkbox" />
      已完成
    </label>

    <div class="actions">
      <button type="submit">{{ editingTask ? '保存修改' : '创建任务' }}</button>
      <button v-if="editingTask" type="button" class="secondary" @click="$emit('cancel')">取消编辑</button>
    </div>
  </form>
</template>

<script>
export default {
  name: 'TaskForm',
  props: {
    editingTask: {
      type: Object,
      default: null,
    },
  },
  data() {
    return {
      form: this.defaultForm(),
    };
  },
  watch: {
    editingTask: {
      immediate: true,
      handler(task) {
        this.form = task
          ? { title: task.title, description: task.description || '', is_done: task.is_done }
          : this.defaultForm();
      },
    },
  },
  methods: {
    defaultForm() {
      return { title: '', description: '', is_done: false };
    },
    submit() {
      this.$emit('save', { ...this.form });
      if (!this.editingTask) {
        this.form = this.defaultForm();
      }
    },
  },
};
</script>
