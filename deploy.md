## アプリデプロイ手順書


###  backend to ECR

1. backendレポジトリに移動

``` cd backend```

2. docker image作成 

```docker build -t {任意の名前} .```

3. ECRにログイン

```aws ecr get-login-password --region <region> | docker login --username AWS --password-stdin <account_id>.dkr.ecr.<region>.amazonaws.com```

4. imageにタグを付与

```docker tag {image}:{version} <account_id>.dkr.ecr.<region>.amazonaws.com/{ECR}:{version}```

5. ECRにpush

```docker push <account_id>.dkr.ecr.<region>.amazonaws.com/{ECR}:{version}```


### frontend to S3


1. frontendレポジトリに移動

``` cd frontend```

2. ビルド生成

```npｍ run build```

3. S3へアップロード

```aws s3 sync ./dist s3://spa-frontend-s3 --delete```