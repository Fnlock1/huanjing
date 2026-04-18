<template>
<div :style='{"width":"100%","padding":"30px 7% 40px","margin":"0px auto","position":"relative","background":"#fff"}'>
    <el-form
	  :style='{"border":"0px solid #eee","padding":"30px 0","alignItems":"flex-start","flexWrap":"wrap","background":"#fff","display":"flex","width":"100%","position":"relative"}'
      class="add-update-preview"
      ref="ruleForm"
      :model="ruleForm"
      :rules="rules"
      label-width="120px"
    >
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="土壤名称" prop="tudimingcheng">
            <el-input v-model="ruleForm.tudimingcheng" placeholder="土壤名称" clearable :disabled="false || ro.tudimingcheng"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="土地类型" prop="tudirayleixing">
            <el-input v-model="ruleForm.tudirayleixing" placeholder="土地类型" clearable :disabled="false || ro.tudirayleixing"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="土壤肥力" prop="turangfeili">
            <el-input v-model="ruleForm.turangfeili" placeholder="土壤肥力" clearable :disabled="false || ro.turangfeili"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="土壤质地" prop="turangzhidi">
            <el-input v-model="ruleForm.turangzhidi" placeholder="土壤质地" clearable :disabled="false || ro.turangzhidi"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="土壤类型" prop="turangleixing">
            <el-input v-model="ruleForm.turangleixing" placeholder="土壤类型" clearable :disabled="false || ro.turangleixing"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="土壤pH值" prop="turangphzhi">
			<el-input-number v-model="ruleForm.turangphzhi" placeholder="土壤pH值" :disabled="ro.turangphzhi"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="有机质含量" prop="youjizhihanliang">
			<el-input-number v-model="ruleForm.youjizhihanliang" placeholder="有机质含量" :disabled="ro.youjizhihanliang"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="氮磷钾含量" prop="danlinjiahanliang">
            <el-input v-model="ruleForm.danlinjiahanliang" placeholder="氮磷钾含量" clearable :disabled="false || ro.danlinjiahanliang"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="氮含量" prop="danhanliang">
			<el-input-number v-model="ruleForm.danhanliang" placeholder="氮含量" :disabled="ro.danhanliang"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="磷含量" prop="linhanliang">
			<el-input-number v-model="ruleForm.linhanliang" placeholder="磷含量" :disabled="ro.linhanliang"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="钾含量" prop="jiahanliang">
			<el-input-number v-model="ruleForm.jiahanliang" placeholder="钾含量" :disabled="ro.jiahanliang"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="盐碱度" prop="yanjiandu">
			<el-input-number v-model="ruleForm.yanjiandu" placeholder="盐碱度" :disabled="ro.yanjiandu"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="重金属含量" prop="zhongjinshuhanliang">
			<el-input-number v-model="ruleForm.zhongjinshuhanliang" placeholder="重金属含量" :disabled="ro.zhongjinshuhanliang"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="土壤湿度" prop="turangshidu">
			<el-input-number v-model="ruleForm.turangshidu" placeholder="土壤湿度" :disabled="ro.turangshidu"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="土壤温度" prop="turangwendu">
			<el-input-number v-model="ruleForm.turangwendu" placeholder="土壤温度" :disabled="ro.turangwendu"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="土壤深度" prop="turangshendu">
			<el-input-number v-model="ruleForm.turangshendu" placeholder="土壤深度" :disabled="ro.turangshendu"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="排水性" prop="paishuixing">
            <el-input v-model="ruleForm.paishuixing" placeholder="排水性" clearable :disabled="false || ro.paishuixing"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="保水能力" prop="baoshuinengli">
            <el-input v-model="ruleForm.baoshuinengli" placeholder="保水能力" clearable :disabled="false || ro.baoshuinengli"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="位置" prop="weizhi">
            <el-input v-model="ruleForm.weizhi" placeholder="位置" clearable :disabled="false || ro.weizhi"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="备注" prop="beizhu">
            <el-input v-model="ruleForm.beizhu" type="textarea" placeholder="备注" clearable :disabled="false || ro.beizhu"></el-input>
          </el-form-item>

      <el-form-item :style='{"width":"100%","padding":"0","margin":"0","textAlign":"center"}'>
        <el-button :style='{"border":"0px solid #eccc19","cursor":"pointer","padding":"0","margin":"0 20px 0 0","color":"#fff","borderRadius":"20px","background":"#0062a5","width":"128px","lineHeight":"40px","fontSize":"14px","height":"40px"}'  type="primary" @click="onSubmit">提交</el-button>
        <el-button :style='{"border":"1px solid #ccc","cursor":"pointer","padding":"0","margin":"0","outline":"none","color":"#666","borderRadius":"20px","background":"none","width":"128px","lineHeight":"40px","fontSize":"14px","height":"40px"}' @click="back()">返回</el-button>
      </el-form-item>
    </el-form>
</div>
</template>

<script>
  export default {
    data() {
      return {
        id: '',
        baseUrl: '',
        ro:{
				tudimingcheng : false,
				tudirayleixing : false,
				turangfeili : false,
				turangzhidi : false,
				turangleixing : false,
				turangphzhi : false,
				youjizhihanliang : false,
				danlinjiahanliang : false,
				danhanliang : false,
				linhanliang : false,
				jiahanliang : false,
				yanjiandu : false,
				zhongjinshuhanliang : false,
				turangshidu : false,
				turangwendu : false,
				turangshendu : false,
				paishuixing : false,
				baoshuinengli : false,
				weizhi : false,
				beizhu : false,
        },
        type: '',
        userTableName: localStorage.getItem('UserTableName'),
        ruleForm: {
          tudimingcheng: '',
          tudirayleixing: '',
          turangfeili: '',
          turangzhidi: '',
          turangleixing: '',
          turangphzhi: '',
          youjizhihanliang: '',
          danlinjiahanliang: '',
          danhanliang: '',
          linhanliang: '',
          jiahanliang: '',
          yanjiandu: '',
          zhongjinshuhanliang: '',
          turangshidu: '',
          turangwendu: '',
          turangshendu: '',
          paishuixing: '',
          baoshuinengli: '',
          weizhi: '',
          beizhu: '',
        },
        rules: {
          tudimingcheng: [
          ],
          turangphzhi: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          youjizhihanliang: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          danhanliang: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          linhanliang: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          jiahanliang: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          yanjiandu: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          zhongjinshuhanliang: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          turangshidu: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          turangwendu: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          turangshendu: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
        },
		centerType: false,
      };
    },
    created() {
		if(this.$route.query.centerType){
			this.centerType = true
		}
      let type = this.$route.query.type ? this.$route.query.type : '';
      this.init(type);
      this.baseUrl = this.$config.baseUrl;
    },
    methods: {
      download(file){
        window.open(`${file}`)
      },
      init(type) {
        this.type = type;
        if(type=='cross'){
          var obj = JSON.parse(localStorage.getItem('crossObj'));
          for (var o in obj){
            if(this.ruleForm.hasOwnProperty(o)){
              this.ruleForm[o] = obj[o];
              this.ro[o] = true;
            }
          }
        }else if(type=='edit'){
			this.info()
		}
        this.$http.get(this.userTableName + '/session', {emulateJSON: true}).then(res => {
          if (res.data.code == 0) {
            var json = res.data.data;
          }
        });
      },
      info() {
        this.$http.get(`soil/detail/${this.$route.query.id}`, {emulateJSON: true}).then(res => {
          if (res.data.code == 0) {
            this.ruleForm = res.data.data;
          }
        });
      },
      onSubmit() {
			this.$refs["ruleForm"].validate(valid => {
				if(valid) {
					this.$http.post(`soil/${this.ruleForm.id?'update':this.centerType?'save':'add'}`, this.ruleForm).then(res => {
						if (res.data.code == 0) {
							this.$message({
								message: '操作成功',
								type: 'success',
								duration: 1500,
								onClose: () => {
									this.$router.go(-1);
								}
							});
						} else {
							this.$message({
								message: res.data.msg,
								type: 'error',
								duration: 1500
							});
						}
					});
				}
			});
		},
		getUUID () {
			return new Date().getTime();
		},
		back() {
			this.$router.go(-1);
		},
    }
  };
</script>

<style rel="stylesheet/scss" lang="scss" scoped>
	.el-date-editor.el-input {
		width: auto;
	}
	
	.add-update-preview .el-form-item :deep() .el-form-item__label {
	  padding: 0 10px 0 0;
	  color: #666;
	  font-weight: 500;
	  width: 120px;
	  font-size: 14px;
	  line-height: 40px;
	  text-align: right;
	}
	
	.add-update-preview .el-form-item :deep() .el-form-item__content {
	  margin-left: 120px;
	}
	
	.add-update-preview .el-input :deep() .el-input__inner {
	  border: 1px solid #ddd;
	  padding: 0 12px;
	  color: #666;
	  font-size: 14px;
	  border-color: #ddd;
	  border-radius: 0px;
	  box-shadow: 0 0 0px rgba(64, 158, 255, .5);
	  background: none;
	  width: auto;
	  border-width: 1px;
	  border-style: solid;
	  min-width: 300px;
	  height: 36px;
	}
	.add-update-preview .el-input-number :deep() .el-input__inner {
		text-align: left;
	  border: 1px solid #ddd;
	  padding: 0 12px;
	  color: #666;
	  font-size: 14px;
	  border-color: #ddd;
	  border-radius: 0px;
	  box-shadow: 0 0 0px rgba(64, 158, 255, .5);
	  background: none;
	  width: auto;
	  border-width: 1px;
	  border-style: solid;
	  min-width: 300px;
	  height: 36px;
	}
	.add-update-preview .el-input-number :deep() .el-input-number__decrease {
		display: none;
	}
	.add-update-preview .el-input-number :deep() .el-input-number__increase {
		display: none;
	}
	
	.add-update-preview .el-textarea :deep() .el-textarea__inner {
	  border: 1px solid #ddd;
	  border-radius: 0px;
	  padding: 12px;
	  box-shadow: 0 0 0px rgba(64, 158, 255, .5);
	  color: #666;
	  background: none;
	  width: 40%;
	  font-size: 14px;
	  height: 120px;
	}
</style>
