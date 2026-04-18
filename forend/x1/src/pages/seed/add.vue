<template>
<div :style='{"width":"100%","padding":"30px 7% 40px","margin":"0px auto","position":"relative","background":"#fff"}'>
    <el-form :style='{"border":"0px solid #eee","padding":"30px 0","alignItems":"flex-start","flexWrap":"wrap","background":"#fff","display":"flex","width":"100%","position":"relative"}' class="add-update-preview" ref="ruleForm" :model="ruleForm" :rules="rules" label-width="120px">
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="种子名称" prop="zhongzimingcheng">
            <el-input v-model="ruleForm.zhongzimingcheng" placeholder="种子名称" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="种子品种" prop="zhongzipinzhong">
            <el-input v-model="ruleForm.zhongzipinzhong" placeholder="种子品种" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="作物类型" prop="zuowuleixing">
            <el-input v-model="ruleForm.zuowuleixing" placeholder="作物类型" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="品牌" prop="pinpai">
            <el-input v-model="ruleForm.pinpai" placeholder="品牌" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="产地" prop="chandi">
            <el-input v-model="ruleForm.chandi" placeholder="产地" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="发芽率" prop="fayoutlv">
			<el-input-number v-model="ruleForm.fayoutlv" placeholder="发芽率"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="生长周期" prop="shengzhouqi">
			<el-input-number v-model="ruleForm.shengzhouqi" placeholder="生长周期(天)"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="适宜温度范围" prop="shiyiwendufanwei">
            <el-input v-model="ruleForm.shiyiwendufanwei" placeholder="适宜温度范围" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="抗病性" prop="kangbingxing">
            <el-input v-model="ruleForm.kangbingxing" placeholder="抗病性" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="抗旱性" prop="kanghanxing">
            <el-input v-model="ruleForm.kanghanxing" placeholder="抗旱性" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="抗寒度" prop="kanghandu">
			<el-input-number v-model="ruleForm.kanghandu" placeholder="抗寒度"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="产量潜力" prop="chanliangqianli">
			<el-input-number v-model="ruleForm.chanliangqianli" placeholder="产量潜力(kg)"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="成熟期" prop="chengshuqi">
            <el-input v-model="ruleForm.chengshuqi" placeholder="成熟期" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="播种季节" prop="bozhongjijie">
            <el-input v-model="ruleForm.bozhongjijie" placeholder="播种季节" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="种子大小" prop="zhongzidaxiao">
            <el-input v-model="ruleForm.zhongzidaxiao" placeholder="种子大小" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="种子颜色" prop="zhongziyanse">
            <el-input v-model="ruleForm.zhongziyanse" placeholder="种子颜色" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="种子纯度" prop="zhongzichundu">
			<el-input-number v-model="ruleForm.zhongzichundu" placeholder="种子纯度(%)"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="保质期" prop="baozhiqi">
			<el-input-number v-model="ruleForm.baozhiqi" placeholder="保质期(月)"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="认证信息" prop="renzhengxinxi">
            <el-input v-model="ruleForm.renzhengxinxi" placeholder="认证信息" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="图片" prop="tupian">
            <el-input v-model="ruleForm.tupian" type="textarea" placeholder="图片" clearable></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="描述" prop="miaoshu">
            <el-input v-model="ruleForm.miaoshu" type="textarea" placeholder="描述" clearable></el-input>
          </el-form-item>
      <el-form-item :style='{"width":"100%","padding":"0","margin":"0","textAlign":"center"}'>
        <el-button :style='{"border":"0px solid #eccc19","cursor":"pointer","padding":"0","margin":"0 20px 0 0","color":"#fff","borderRadius":"20px","background":"#0062a5","width":"128px","lineHeight":"40px","fontSize":"14px","height":"40px"}' type="primary" @click="onSubmit">提交</el-button>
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
        ro: {},
        type: '',
        userTableName: localStorage.getItem('UserTableName'),
        ruleForm: {
          zhongzimingcheng: '', zhongzipinzhong: '', zuowuleixing: '', pinpai: '', chandi: '',
          fayoutlv: '', shengzhouqi: '', shiyiwendufanwei: '', kangbingxing: '', kanghanxing: '',
          kanghandu: '', chanliangqianli: '', chengshuqi: '', bozhongjijie: '', zhongzidaxiao: '',
          zhongziyanse: '', zhongzichundu: '', baozhiqi: '', renzhengxinxi: '', tupian: '', miaoshu: '',
        },
        rules: {
          zhongzimingcheng: [{ required: true, message: '请输入种子名称', trigger: 'blur' }],
          fayoutlv: [{ validator: this.$validate.isNumber, trigger: 'blur' }],
          chanliangqianli: [{ validator: this.$validate.isNumber, trigger: 'blur' }],
        },
		centerType: false,
      };
    },
    created() {
		if(this.$route.query.centerType) this.centerType = true
        let type = this.$route.query.type || '';
        this.init(type);
        this.baseUrl = this.$config.baseUrl;
    },
    methods: {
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
      },
      info() {
        this.$http.get(`seed/detail/${this.$route.query.id}`, {emulateJSON: true}).then(res => {
          if (res.data.code == 0) this.ruleForm = res.data.data;
        });
      },
      onSubmit() {
			this.$refs["ruleForm"].validate(valid => {
				if(valid) {
					this.$http.post(`seed/${this.ruleForm.id?'update':this.centerType?'save':'add'}`, this.ruleForm).then(res => {
						if (res.data.code == 0) {
							this.$message({ message: '操作成功', type: 'success', duration: 1500, onClose: () => this.$router.go(-1) });
						} else {
							this.$message({ message: res.data.msg, type: 'error', duration: 1500 });
						}
					});
				}
			});
		},
		back() { this.$router.go(-1); },
    }
  };
</script>

<style rel="stylesheet/scss" lang="scss" scoped>
	.add-update-preview .el-form-item :deep() .el-form-item__label { padding: 0 10px 0 0; color: #666; font-weight: 500; width: 120px; font-size: 14px; line-height: 40px; text-align: right; }
	.add-update-preview .el-form-item :deep() .el-form-item__content { margin-left: 120px; }
	.add-update-preview .el-input :deep() .el-input__inner { border: 1px solid #ddd; padding: 0 12px; color: #666; font-size: 14px; border-radius: 0px; background: none; min-width: 300px; height: 36px; }
	.add-update-preview .el-input-number :deep() .el-input__inner { text-align: left; border: 1px solid #ddd; padding: 0 12px; color: #666; font-size: 14px; border-radius: 0px; background: none; min-width: 300px; height: 36px; }
	.add-update-preview .el-input-number :deep() .el-input-number__decrease, .add-update-preview .el-input-number :deep() .el-input-number__increase { display: none; }
	.add-update-preview .el-textarea :deep() .el-textarea__inner { border: 1px solid #ddd; border-radius: 0px; padding: 12px; color: #666; background: none; width: 40%; font-size: 14px; height: 120px; }
</style>
