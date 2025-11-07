import * as yup from 'yup'

export const loginSchema = yup.object({
  email: yup.string().email('Invalid email').required('Email is required'),
  password: yup.string().min(8, 'At least 8 characters').required('Password is required'),
})

export const registerSchema = yup.object({
  username: yup.string().required('username is required'),
  email: yup.string().email('Invalid email').required('Email is required'),
  password: yup.string().min(8, 'Password must be at least 8 characters').required('Password is required'),
})



export const todoSchema = yup.object({
  title: yup.string().required("Title is required").min(3, "Minimum 3 characters"),
  description: yup
    .string()
    .required("Description is required")
    .min(5, "Minimum 5 characters"),
});
