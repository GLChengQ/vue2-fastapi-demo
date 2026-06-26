<template>
  <section class="panel">
    <h2>任务管理</h2>
    <p class="hint">这里用于演示表单创建、列表渲染、编辑、删除与状态统计。</p>

    <div class="toolbar">
      <button type="button" class="secondary" @click="loadTasks">刷新列表</button>
      <button type="button" @click="initDemoData">初始化示例数据</button>
      <span class="status" :class="statusClass">{{ statusText }}</span>
    </div>

    <task-stats :tasks="tasks" />
    <task-form :editing-task="editingTask" @save="handleSave" @cancel="clearEditing" />
    <task-list :tasks="tasks" @edit="startEditing" @remove="handleDelete" @toggle="handleToggle" />
  </section>
</template>

<script>
import TaskForm from '@/components/TaskForm.vue';
import TaskList from '@/components/TaskList.vue';
import TaskStats from '@/components/TaskStats.vue';
import { createTask, deleteTask, fetchTasks, seedDemoTasks, updateTask } from '@/services/api';

export default {
  name: 'TasksPage',
  components: { TaskForm, TaskList, TaskStats },
  data() {
    return {
      tasks: [],
      editingTask: null,
      loading: false,
      error: '',
      seededOnce: false,
    };
  },
  computed: {
    statusText() {
      if (this.loading) {
        return '正在加载...';
      }
      return this.error || '可以直接新建、编辑和删除任务';
    },
    statusClass() {
      return {
        loading: this.loading,
        error: Boolean(this.error),
      };
    },
  },
  created() {
    this.loadTasks();
  },
  methods: {
    async loadTasks() {
      this.loading = true;
      this.error = '';
      try {
        const { data } = await fetchTasks();
        this.tasks = data;
        if (!this.tasks.length && !this.seededOnce) {
          await this.initDemoData(true);
        }
      } catch (error) {
        this.tasks = [];
        this.error = '任务列表加载失败，请确认后端已启动且能连接 MySQL。';
      } finally {
        this.loading = false;
      }
    },
    async initDemoData(silent = false) {
      this.loading = true;
      this.error = '';
      try {
        await seedDemoTasks();
        this.seededOnce = true;
        await this.loadTasks();
        if (!silent) {
          this.error = '示例数据已初始化。';
        }
      } catch (error) {
        this.error = '初始化示例数据失败，请检查后端接口。';
      } finally {
        this.loading = false;
      }
    },
    async handleSave(payload) {
      this.loading = true;
      this.error = '';
      try {
        if (this.editingTask) {
          await updateTask(this.editingTask.id, payload);
        } else {
          await createTask(payload);
        }
        this.editingTask = null;
        await this.loadTasks();
      } catch (error) {
        this.error = '保存失败，请检查后端接口。';
      } finally {
        this.loading = false;
      }
    },
    startEditing(task) {
      this.editingTask = { ...task };
    },
    clearEditing() {
      this.editingTask = null;
    },
    async handleDelete(task) {
      this.loading = true;
      this.error = '';
      try {
        await deleteTask(task.id);
        if (this.editingTask && this.editingTask.id === task.id) {
          this.editingTask = null;
        }
        await this.loadTasks();
      } catch (error) {
        this.error = '删除失败，请检查后端接口。';
      } finally {
        this.loading = false;
      }
    },
    async handleToggle(task) {
      this.loading = true;
      this.error = '';
      try {
        await updateTask(task.id, {
          title: task.title,
          description: task.description,
          is_done: !task.is_done,
        });
        await this.loadTasks();
      } catch (error) {
        this.error = '状态切换失败，请检查后端接口。';
      } finally {
        this.loading = false;
      }
    },
  },
};
</script>
