export const basePath = process.env.VUE_APP_API_BASE_PATH ;

export const APIurls = {
  signup: "/auth/signup",
  login: "/auth/login",
  getTodo: "/todos/todo-list",
  addTodo: "/todos/add-todo",
  getSingleTodo: (id) => `/todos/${id}`,
  updateTodo: (id) => `/todos/${id}`,
  deleteTodo: (id) => `/todos/${id}`,
};
