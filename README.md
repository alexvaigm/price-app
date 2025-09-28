# price-app

## FastAPI Price Service

### Local Development

1. **Build Docker image:**
   ```sh
   docker build -t price-app .
   ```
2. **Run locally:**
   ```sh
   docker run -p 8000:8000 price-app
   ```
3. **Test API:**
   ```sh
   curl "http://localhost:8000/price?product_id=1"
   # Returns: 10.99
   ```

---

### Kubernetes Deployment (with Helm & Ingress)

1. **Install dependencies:**
   - [Helm](https://helm.sh/)
   - [kubectl](https://kubernetes.io/docs/tasks/tools/)
   - [Minikube](https://minikube.sigs.k8s.io/) or your preferred k8s cluster

2. **Install the chart:**
   ```sh
   helm install price-app ./chart
   ```

3. **Check resources:**
   ```sh
   kubectl get all
   kubectl get ingress
   ```

4. **Test Ingress (Minikube example):**
   - Add `price-app.local` to your `/etc/hosts` pointing to Minikube IP:
     ```sh
     echo "$(minikube ip) price-app.local" | sudo tee -a /etc/hosts
     ```
   - Test the API:
     ```sh
     curl "http://price-app.local/price?product_id=1"
     # Returns: 10.99
     ```

---

### Horizontal Pod Autoscaler (HPA)
- The Helm chart includes an HPA for auto-scaling based on CPU usage.
- Default values: minReplicas=2, maxReplicas=10, targetCPUUtilizationPercentage=70
- To customize, edit `values.yaml` under the `hpa:` section.
- Check HPA status:
  ```sh
  kubectl get hpa
  ```

---

### CI/CD Pipeline (GitHub Actions)
- The project includes a GitHub Actions workflow for:
  - Linting and testing the FastAPI app
  - Building and pushing the Docker image to DockerHub
  - Linting and deploying the Helm chart to your Kubernetes cluster
- Required secrets:
  - `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` for DockerHub access
  - `KUBECONFIG` (base64-encoded) for cluster access
- The pipeline runs on every push or PR to `main`.

---

### API Endpoint
- `GET /price?product_id=1`  
  Returns: price as plain text (e.g., `10.99`)