<template>
  <div class="todo">
    <div class="todo__card">
      <h2>Add New Todo</h2>


      <Form class="todo__form" :validation-schema="todoSchema" @submit="onSubmit">
        <div class="form-group">
          <Field
            name="title"
            as="input"
            type="text"
            placeholder="Enter Title"
          />
          <ErrorMessage name="title" class="error-message" />
        </div>

        <div class="form-group">
          <Field
            name="description"
            as="textarea"
            placeholder="Enter Description"
          />
          <ErrorMessage name="description" class="error-message" />
        </div>

        <button type="submit">Add Todo</button>
      </Form>
    </div>
  </div>
</template>


<script setup>
import { Field, Form, ErrorMessage } from "vee-validate";
import { ApiRequest } from "@/services/ApiRequest";
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import { todoSchema } from "@/validation/schema"; 

const router = useRouter();
const toast = useToast();


const onSubmit = async (values, { resetForm }) => {
  try {
    await ApiRequest.addTodo(values);
    toast.success("Todo added successfully!");
    resetForm();
    router.push("/todo-list");
  } catch (error) {
    console.error(error);
    toast.error(error?.response?.data?.detail || "Failed to add todo");
  }
};
</script>

<style lang="scss" scoped>
.todo {
  min-height: 90vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: $background-color;
  color: #fff;
  padding: 2rem;

  &__card {
    background: rgba(255, 255, 255, 0.05);
    padding: 40px;
    border-radius: 12px;
    width: 100%;
    max-width: 500px;
  }

  h2 {
    font-size: 1.8rem;
    font-weight: 700;
    color: $primary-color;
    margin-bottom: 24px;
    text-align: center;
  }

  &__form {
    display: flex;
    flex-direction: column;
    gap: 18px;

    input,
    textarea {
      width: 100%;
      padding: 13px;
      border: 1px solid #444;
      border-radius: $border-radius;
      font-size: 1rem;
      background: #1b1b1b;
      color: white;
      outline: none;
      transition: border-color 0.3s ease;

      &::placeholder {
        color: #aaa;
      }

      &:focus {
        border-color: $primary-color;
      }
    }

    textarea {
      min-height: 120px;
      resize: none;
    }

    .error-message {
      color: #ef4444;
      font-size: 0.9rem;
      margin-top: 8px;
    }

    button {
      width: 100%;
      background: $primary-color;
      color: white;
      padding: 13px;
      border: none;
      border-radius: $border-radius;
      font-weight: bold;
      cursor: pointer;
      transition: $transition;

      &:hover {
        background: darken($primary-color, 5%);
        transform: translateY(-2px);
        box-shadow: 0 6px 15px rgba(0, 0, 0, 0.3);
      }
    }
  }
}
</style>
