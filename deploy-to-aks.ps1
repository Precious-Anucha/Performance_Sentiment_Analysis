param(
    [string]$acrName = "AIPerformanceRegistry",
    [string]$resourceGroup = "Churn_prediction",
    [string]$aksName = "AI-Performance-Module-Cluster",
    [string]$imageName = "performance-sentiment",
    [string]$tag = "v1"
)

Write-Host "Starting AKS/ACR deployment script..." -ForegroundColor Cyan

# Ensure Azure CLI is logged in
az account show 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Azure CLI not logged in. Running az login..." -ForegroundColor Yellow
    az login | Out-Null
}

# Get ACR login server
$acrLoginServer = az acr show --name $acrName --resource-group $resourceGroup --query loginServer -o tsv
if ($LASTEXITCODE -ne 0 -or -not $acrLoginServer) {
    Write-Host "Failed to get ACR login server. Check ACR name and resource group." -ForegroundColor Red
    exit 1
}

Write-Host "Logging in to ACR: $acrLoginServer" -ForegroundColor Green
az acr login --name $acrName | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "ACR login failed. Verify your Azure credentials and ACR access." -ForegroundColor Red
    exit 1
}

# Build the Docker image locally
Write-Host "Building Docker image: $imageName" -ForegroundColor Green
$env:DOCKER_BUILDKIT = '0'
docker build -t $imageName .
if ($LASTEXITCODE -ne 0) {
    Write-Host "Docker build failed. Check the Dockerfile and build output." -ForegroundColor Red
    exit 1
}

# Tag and push to ACR
$imageTag = "${acrLoginServer}/${imageName}:${tag}"
Write-Host "Tagging image as: $imageTag" -ForegroundColor Green
docker tag $imageName $imageTag
if ($LASTEXITCODE -ne 0) {
    Write-Host "Docker tag failed." -ForegroundColor Red
    exit 1
}

Write-Host "Pushing image to ACR..." -ForegroundColor Green
docker push $imageTag
if ($LASTEXITCODE -ne 0) {
    Write-Host "Docker push failed." -ForegroundColor Red
    exit 1
}

# Attach ACR to AKS and get credentials
Write-Host "Attaching ACR to AKS cluster..." -ForegroundColor Green
az aks update --resource-group $resourceGroup --name $aksName --attach-acr $acrName | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to attach ACR to AKS. Check cluster and registry names." -ForegroundColor Red
    exit 1
}

Write-Host "Getting AKS credentials..." -ForegroundColor Green
az aks get-credentials --resource-group $resourceGroup --name $aksName --overwrite-existing | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to get AKS credentials." -ForegroundColor Red
    exit 1
}

# Deploy to AKS
Write-Host "Applying Kubernetes manifest..." -ForegroundColor Green
kubectl apply -f .\aks-deployment.yaml
if ($LASTEXITCODE -ne 0) {
    Write-Host "kubectl apply failed." -ForegroundColor Red
    exit 1
}

Write-Host "Deployment complete. Use kubectl get svc deployment performance-sentiment to see the external IP." -ForegroundColor Cyan
