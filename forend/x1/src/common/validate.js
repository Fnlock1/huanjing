/**
 * 表单验证工具
 */
export default {
  /**
   * 验证手机号
   */
  isPhone (rule, value, callback) {
    if (!value) {
      callback()
    } else {
      const reg = /^1[3-9]\d{9}$/
      if (reg.test(value)) {
        callback()
      } else {
        callback(new Error('请输入正确的手机号'))
      }
    }
  },
  /**
   * 验证手机号（简化版）
   */
  isMobile (rule, value, callback) {
    if (!value) {
      callback()
    } else {
      const reg = /^1[3-9]\d{9}$/
      if (reg.test(value)) {
        callback()
      } else {
        callback(new Error('请输入正确的手机号'))
      }
    }
  },
  /**
   * 验证手机号2（返回布尔值）
   */
  isMobile2 (value) {
    const reg = /^1[3-9]\d{9}$/
    return reg.test(value)
  },
  /**
   * 验证身份证
   */
  isIdentity (rule, value, callback) {
    if (!value) {
      callback()
    } else {
      const reg = /(^\d{15}$)|(^\d{18}$)|(^\d{17}(\d|X|x)$)/
      if (reg.test(value)) {
        callback()
      } else {
        callback(new Error('请输入正确的身份证号码'))
      }
    }
  },
  /**
   * 验证邮箱
   */
  isEmail (rule, value, callback) {
    if (!value) {
      callback()
    } else {
      const reg = /^[a-zA-Z0-9_-]+@[a-zA-Z0-9_-]+(\.[a-zA-Z0-9_-]+)+$/
      if (reg.test(value)) {
        callback()
      } else {
        callback(new Error('请输入正确的邮箱地址'))
      }
    }
  }
}
