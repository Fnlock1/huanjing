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
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="当地时间" prop="dangdishijian">
              <el-date-picker
				  :disabled=" false  ||ro.dangdishijian"
                  value-format="yyyy-MM-dd HH:mm:ss"
                  v-model="ruleForm.dangdishijian" 
                  type="datetime"
                  placeholder="当地时间">
              </el-date-picker>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="地面温度" prop="dimianwendu">
			<el-input-number v-model="ruleForm.dimianwendu" placeholder="地面温度" :disabled="ro.dimianwendu"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="气象站大气压" prop="qixiangzhandaqiya">
			<el-input-number v-model="ruleForm.qixiangzhandaqiya" placeholder="气象站大气压" :disabled="ro.qixiangzhandaqiya"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="海平面大气压" prop="haipingmiandaqiya">
			<el-input-number v-model="ruleForm.haipingmiandaqiya" placeholder="海平面大气压" :disabled="ro.haipingmiandaqiya"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="相对湿度" prop="xiangduishidu">
			<el-input-number v-model="ruleForm.xiangduishidu" placeholder="相对湿度" :disabled="ro.xiangduishidu"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="风向" prop="fengxiang">
            <el-input v-model="ruleForm.fengxiang" 
                placeholder="风向" clearable :disabled=" false  ||ro.fengxiang"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="特殊天气" prop="teshutianqi">
            <el-input v-model="ruleForm.teshutianqi" 
                placeholder="特殊天气" clearable :disabled=" false  ||ro.teshutianqi"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="平均风速" prop="pingjunfengsu">
			<el-input-number v-model="ruleForm.pingjunfengsu" placeholder="平均风速" :disabled="ro.pingjunfengsu"></el-input-number>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="重要天气" prop="zhongyaotianqi">
            <el-input v-model="ruleForm.zhongyaotianqi" 
                placeholder="重要天气" clearable :disabled=" false  ||ro.zhongyaotianqi"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="总云量" prop="zongyunliang">
            <el-input v-model="ruleForm.zongyunliang" 
                placeholder="总云量" clearable :disabled=" false  ||ro.zongyunliang"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="能见度" prop="nengjiandu">
            <el-input v-model="ruleForm.nengjiandu" 
                placeholder="能见度" clearable :disabled=" false  ||ro.nengjiandu"></el-input>
          </el-form-item>
          <el-form-item :style='{"width":"100%","padding":"10px","margin":"0 0 10px","background":"none","display":"inline-block"}' label="露点温度" prop="ludianwendu">
			<el-input-number v-model="ruleForm.ludianwendu" placeholder="露点温度" :disabled="ro.ludianwendu"></el-input-number>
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
	  let self = this
      return {
        id: '',
        baseUrl: '',
        ro:{
				dangdishijian : false,
				dimianwendu : false,
				qixiangzhandaqiya : false,
				haipingmiandaqiya : false,
				xiangduishidu : false,
				fengxiang : false,
				teshutianqi : false,
				pingjunfengsu : false,
				zhongyaotianqi : false,
				zongyunliang : false,
				nengjiandu : false,
				ludianwendu : false,
        },
        type: '',
        userTableName: localStorage.getItem('UserTableName'),
        ruleForm: {
          dangdishijian: '',
          dimianwendu: '',
          qixiangzhandaqiya: '',
          haipingmiandaqiya: '',
          xiangduishidu: '',
          fengxiang: '',
          teshutianqi: '',
          pingjunfengsu: '',
          zhongyaotianqi: '',
          zongyunliang: '',
          nengjiandu: '',
          ludianwendu: '',
        },


        rules: {
          dangdishijian: [
          ],
          dimianwendu: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          qixiangzhandaqiya: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          haipingmiandaqiya: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          xiangduishidu: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          fengxiang: [
          ],
          teshutianqi: [
          ],
          pingjunfengsu: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
          zhongyaotianqi: [
          ],
          zongyunliang: [
          ],
          nengjiandu: [
          ],
          ludianwendu: [
            { validator: this.$validate.isNumber, trigger: 'blur' },
          ],
        },
		centerType: false,
      };
    },
    computed: {



    },
    components: {
    },
    created() {
		if(this.$route.query.centerType){
			this.centerType = true
		}
	  //this.bg();
      let type = this.$route.query.type ? this.$route.query.type : '';
      this.init(type);
      this.baseUrl = this.$config.baseUrl;
      this.ruleForm.dangdishijian = this.getCurDateTime()
    },
    methods: {
      getMakeZero(s) {
          return s < 10 ? '0' + s : s;
      },
      // 下载
      download(file){
        window.open(`${file}`)
      },
      // 初始化
      init(type) {
        this.type = type;
        if(type=='cross'){
          var obj = JSON.parse(localStorage.getItem('crossObj'));
          for (var o in obj){
            if(o=='dangdishijian'){
              this.ruleForm.dangdishijian = obj[o];
              this.ro.dangdishijian = true;
              continue;
            }
            if(o=='dimianwendu'){
              this.ruleForm.dimianwendu = obj[o];
              this.ro.dimianwendu = true;
              continue;
            }
            if(o=='qixiangzhandaqiya'){
              this.ruleForm.qixiangzhandaqiya = obj[o];
              this.ro.qixiangzhandaqiya = true;
              continue;
            }
            if(o=='haipingmiandaqiya'){
              this.ruleForm.haipingmiandaqiya = obj[o];
              this.ro.haipingmiandaqiya = true;
              continue;
            }
            if(o=='xiangduishidu'){
              this.ruleForm.xiangduishidu = obj[o];
              this.ro.xiangduishidu = true;
              continue;
            }
            if(o=='fengxiang'){
              this.ruleForm.fengxiang = obj[o];
              this.ro.fengxiang = true;
              continue;
            }
            if(o=='teshutianqi'){
              this.ruleForm.teshutianqi = obj[o];
              this.ro.teshutianqi = true;
              continue;
            }
            if(o=='pingjunfengsu'){
              this.ruleForm.pingjunfengsu = obj[o];
              this.ro.pingjunfengsu = true;
              continue;
            }
            if(o=='zhongyaotianqi'){
              this.ruleForm.zhongyaotianqi = obj[o];
              this.ro.zhongyaotianqi = true;
              continue;
            }
            if(o=='zongyunliang'){
              this.ruleForm.zongyunliang = obj[o];
              this.ro.zongyunliang = true;
              continue;
            }
            if(o=='nengjiandu'){
              this.ruleForm.nengjiandu = obj[o];
              this.ro.nengjiandu = true;
              continue;
            }
            if(o=='ludianwendu'){
              this.ruleForm.ludianwendu = obj[o];
              this.ro.ludianwendu = true;
              continue;
            }
          }
        }else if(type=='edit'){
			this.info()
		}
        // 获取用户信息
        this.$http.get(this.userTableName + '/session', {emulateJSON: true}).then(res => {
          if (res.data.code == 0) {
            var json = res.data.data;
          }
        });

		if (localStorage.getItem('raffleType') && localStorage.getItem('raffleType') != null) {
			localStorage.removeItem('raffleType')
			setTimeout(() => {
				this.onSubmit()
			}, 300)
		}
      },

    // 多级联动参数
      // 多级联动参数
      info() {
        this.$http.get(`qihoushuju/detail/${this.$route.query.id}`, {emulateJSON: true}).then(res => {
          if (res.data.code == 0) {
            this.ruleForm = res.data.data;
          }
        });
      },
      // 提交
      onSubmit() {
			//更新跨表属性
			var crossuserid;
			var crossrefid;
			var crossoptnum;
			this.$refs["ruleForm"].validate(valid => {
				if(valid) {
					if(this.type=='cross'){
						var statusColumnName = localStorage.getItem('statusColumnName');
						var statusColumnValue = localStorage.getItem('statusColumnValue');
						if(statusColumnName && statusColumnName!='') {
							var obj = JSON.parse(localStorage.getItem('crossObj'));
							if(!statusColumnName.startsWith("[")) {
								for (var o in obj){
									if(o==statusColumnName){
										obj[o] = statusColumnValue;
									}
								}
								var table = localStorage.getItem('crossTable');
								this.$http.post(table+'/update', obj).then(res => {});
							} else {
								crossuserid=Number(localStorage.getItem('frontUserid'));
								crossrefid=obj['id'];
								crossoptnum=localStorage.getItem('statusColumnName');
								crossoptnum=crossoptnum.replace(/\[/,"").replace(/\]/,"");
							}
						}
					}
					if(crossrefid && crossuserid) {
						this.ruleForm.crossuserid=crossuserid;
						this.ruleForm.crossrefid=crossrefid;
						var params = {
							page: 1,
							limit: 10,
							crossuserid:crossuserid,
							crossrefid:crossrefid,
						}
						this.$http.get('qihoushuju/list', {
							params: params
						}).then(res => {
							if(res.data.data.total>=crossoptnum) {
								this.$message({
									message: localStorage.getItem('tips'),
									type: 'error',
									duration: 1500,
								});
								return false;
							} else {
								// 跨表计算


								this.$http.post(`qihoushuju/${this.ruleForm.id?'update':this.centerType?'save':'add'}`, this.ruleForm).then(res => {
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
					} else {


						this.$http.post(`qihoushuju/${this.ruleForm.id?'update':this.centerType?'save':'add'}`, this.ruleForm).then(res => {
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
				}
			});
		},
		// 获取uuid
		getUUID () {
			return new Date().getTime();
		},
		// 返回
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
	
	.add-update-preview .el-select :deep() .el-input__inner {
	  border-radius: 0px;
	  padding: 0 10px;
	  color: #666;
	  background: none;
	  width: auto;
	  font-size: 14px;
	  border-color: #ddd;
	  border-width: 1px;
	  border-style: solid;
	  min-width: 350px;
	  height: 36px;
	}
	
	.add-update-preview .el-date-editor :deep() .el-input__inner {
	  border-radius: 0px;
	  padding: 0 10px 0 30px;
	  color: #666;
	  background: none;
	  width: auto;
	  font-size: 14px;
	  border-color: #ddd;
	  border-width: 1px;
	  border-style: solid;
	  min-width: 250px;
	  height: 36px;
	}
	
	.add-update-preview :deep() .el-upload--picture-card {
		background: transparent;
		border: 0;
		border-radius: 0;
		width: auto;
		height: auto;
		line-height: initial;
		vertical-align: middle;
	}
	
	.add-update-preview :deep() .upload .upload-img {
	  cursor: pointer;
	  border-radius: 2px;
	  color: #999;
	  background: none;
	  width: 80px;
	  font-size: 24px;
	  border-color: #ddd;
	  border-width: 1px;
	  line-height: 80px;
	  border-style: solid;
	  text-align: center;
	  height: 80px;
	}
	
	.add-update-preview :deep() .el-upload-list .el-upload-list__item {
	  cursor: pointer;
	  border-radius: 2px;
	  color: #999;
	  background: none;
	  width: 80px;
	  font-size: 24px;
	  border-color: #ddd;
	  border-width: 1px;
	  line-height: 80px;
	  border-style: solid;
	  text-align: center;
	  height: 80px;
	}
	
	.add-update-preview :deep() .el-upload .el-icon-plus {
	  cursor: pointer;
	  border-radius: 2px;
	  color: #999;
	  background: none;
	  width: 80px;
	  font-size: 24px;
	  border-color: #ddd;
	  border-width: 1px;
	  line-height: 80px;
	  border-style: solid;
	  text-align: center;
	  height: 80px;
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
