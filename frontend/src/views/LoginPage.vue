<template>
  <div class="auth">
    <div class="auth__card">
      <h2>Login to Your Account</h2>


      <Form class="auth__form" :validation-schema="schema" @submit="onSubmit">
        <div class="form-group">
          <Field
            name="email"
            as="input"
            type="text"
            placeholder="Enter email"
            class="input"
          />
          <ErrorMessage name="email" class="error-message" />
        </div>

        <div class="form-group">
          <Field
            name="password"
            as="input"
            type="password"
            placeholder="Enter password"
            class="input"
          />
          <ErrorMessage name="password" class="error-message" />
        </div>

        <button type="submit">Login</button>
      </Form>

      <p>
        Don't have an account?
        <router-link to="/signup">Signup</router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { Field, Form, ErrorMessage } from "vee-validate";
import { loginSchema as schema } from "@/validation/schema";
import { ApiRequest } from "@/services/ApiRequest";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";

const router = useRouter();
const toast = useToast();

const onSubmit = async (values, { resetForm }) => {
  try {
    const res = await ApiRequest.login(values);
    console.log("res::",res?.data)
    localStorage.setItem("token", res?.data?.token); 
    toast.success("Login successful!");
    resetForm();

    router.push("/add-todo");
  } catch (error) {
    console.error(error);
    toast.error(error?.response?.data?.detail || "Invalid credentials");
  }
};
</script>

<style lang="scss" scoped>
.auth {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 90vh;
  background: $background-color;
  color: $text-color;
  text-align: center;

  &__card {
    background: $secondary-color;
    padding: 40px;
    border-radius: $border-radius;
    box-shadow: 0 0 20px rgba(0, 0, 0, 0.4);
    width: 100%;
    max-width: 400px;
  }

  h2 {
    font-size: 1.8rem;
    font-weight: 700;
    margin-bottom: 24px;
    color: $primary-color;
  }

  &__form {
    display: flex;
    flex-direction: column;
    gap: 18px;

    .form-group {
      width: 100%;
      text-align: left;
    }

    input {
      width: 100%;
      padding: 13px;
      border: 1px solid lighten($secondary-color, 10%);
      border-radius: $border-radius;
      font-size: 1rem;
      background: darken($secondary-color, 3%);
      color: $text-color;
      outline: none;
      transition: $transition;

      &::placeholder {
        color: lighten($text-color, 30%);
      }

      &:focus {
        border-color: $primary-color;
      }
    }

    .error-message {
      color: #ef4444;
      font-size: 0.9rem;
      margin-top: 4px;
      display: block;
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
        background: lighten($primary-color, 5%);
      }
    }
  }

  p {
    margin-top: 20px;
    color: lighten($text-color, 25%);

    a {
      color: $primary-color;
      font-weight: 600;
      text-decoration: none;
      transition: $transition;

      &:hover {
        text-decoration: underline;
      }
    }
  }
}
</style>
