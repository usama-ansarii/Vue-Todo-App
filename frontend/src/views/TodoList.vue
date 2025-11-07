<template>
  <div class="todos container">
    <h2>Your Todos</h2>
    <ul class="todos__list">
      <li v-for="todo in todos" :key="todo.id" class="todos__item">
        <div class="todos__content">
          <h3>{{ todo.title }}</h3>
          <p>{{ todo.description }}</p>
        </div>
        <div class="todos__actions">
          <button class="edit-btn" @click="editTodo(todo._id)">Edit</button>
          <button class="delete-btn" @click="deleteTodo(todo._id)">
            Delete
          </button>
        </div>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { ApiRequest } from "@/services/ApiRequest";
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";

const todos = ref([]);
const toast = useToast();
const router = useRouter();

// ✅ Fetch all todos
const getTodos = async () => {
  try {
    const res = await ApiRequest.getTodo();
    todos.value = res.data.todos;
  } catch (error) {
    console.error("Error fetching todos:", error);
    toast.error(error?.response?.data?.detail || "Failed to fetch todos");
  }
};

// ✅ Delete a todo
const deleteTodo = async (id) => {
  try {
    if (!id) {
      console.error("Delete called with undefined ID");
      toast.error("Invalid todo ID");
      return;
    }

    await ApiRequest.deleteTodo(id);
    todos.value = todos.value.filter((todo) => todo._id !== id); // ✅ FIXED
    toast.success("Todo deleted successfully!");
  } catch (error) {
    console.error("Error deleting todo:", error);
    toast.error(error?.response?.data?.detail || "Failed to delete todo");
  }
};

// ✅ Edit redirect
const editTodo = (id) => {
  if (!id) {
    toast.error("Invalid todo ID");
    return;
  }
  router.push(`/edit-todo/${id}`);
};

onMounted(() => {
  getTodos();
});
</script>
<style lang="scss" scoped>
.todos {
  max-width: 700px;
  margin: 3rem auto;
  background: #f9fafb;
  padding: 2rem;
  border-radius: $border-radius;
  box-shadow: 0 3px 8px rgba(0, 0, 0, 0.05);

  h2 {
    text-align: center;
    color: $primary-color;
    margin-bottom: 2rem;
    font-size: 1.8rem;
  }

  &__list {
    list-style: none;
    padding: 0;
    margin: 0;
  }

  &__item {
    background: white;
    border-radius: $border-radius;
    padding: 1.2rem 1rem;
    margin-bottom: 1rem;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    transition: transform 0.2s ease, box-shadow 0.2s ease;

    &:hover {
      transform: translateY(-3px);
      box-shadow: 0 4px 10px rgba(0, 0, 0, 0.08);
    }

    h3 {
      margin: 0 0 0.4rem 0;
      color: $secondary-color;
      font-size: 1.2rem;
    }

    p {
      margin: 0;
      color: #666;
      font-size: 0.95rem;
    }

    .todos__actions {
      display: flex;
      align-items: center;
    }

    .edit-btn,
    .delete-btn {
      padding: 0.5rem 1rem;
      border: none;
      border-radius: $border-radius;
      font-weight: 600;
      margin-left: 0.6rem;
      cursor: pointer;
      transition: all 0.2s ease;
    }

    .edit-btn {
      background: $primary-color;
      color: #fff;

      &:hover {
        background: darken($primary-color, 5%);
      }
    }

    .delete-btn {
      background: #e74c3c;
      color: #fff;

      &:hover {
        background: darken(#e74c3c, 7%);
      }
    }
  }
}
</style>
