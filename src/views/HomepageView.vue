<template>
  <div class="container">
    <div class="filter-bar">
      <label>
        <input type="checkbox" v-model="filters.important" @change="updateFilter" />
        Important
      </label>
      <label>
        <input type="checkbox" v-model="filters.urgent" @change="updateFilter" />
        Urgent
      </label>
      <label>
        <input type="checkbox" v-model="filters.regular" @change="updateFilter" />
        Regular
      </label>
      <label>
        <input type="checkbox" v-model="filters.all" @change="updateFilter" />
        All
      </label>
      <button class="logout-button" @click="logout">Logout</button>
    </div>

    <TaskTable :filters="filters" />
  </div>
</template>

<script>
import TaskTable from '@/components/TaskTable.vue'

export default {
  name: 'TaskView',
  components: {
    TaskTable,
  },
  data() {
    return {
      filters: {
        important: false,
        urgent: false,
        regular: false,
        all: true, // "All" is checked by default
      },
    }
  },
  methods: {
    updateFilter() {
      if (this.filters.important || this.filters.urgent || this.filters.regular) {
        this.filters.all = false
      }

      if (!this.filters.important && !this.filters.urgent && !this.filters.regular) {
        this.filters.all = true
      }
    },

    logout() {
      this.$router.push('/')
    },
  },
}
</script>

<style scoped>
.container {
  padding: 2rem;
  font-family: 'Segoe UI', sans-serif;
  background-color: #000;
  color: white;
  min-height: 100vh;
}

.filter-bar {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  margin-bottom: 2rem;
  flex-wrap: wrap;
}

.filter-bar label {
  font-size: 1rem;
  cursor: pointer;
}

.filter-bar input[type='checkbox'] {
  margin-right: 0.5rem;
  transform: scale(1.2);
}

.logout-button {
  margin-left: auto;
  padding: 0.5rem 1rem;
  background-color: #9b59b6;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-weight: bold;
  transition: background-color 0.3s ease;
}

.logout-button:hover {
  background-color: #8e44ad;
}
</style>
