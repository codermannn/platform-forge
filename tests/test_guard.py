import importlib.util
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / ".claude/hooks/guard.py"
spec = importlib.util.spec_from_file_location("guard", PATH)
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)

ALLOWED = [
    "ls -la", "docker ps", "docker logs web", "git commit -m 'explain kubectl delete'",
    "kubectl --context kind-forge get pods", "kubectl get pods --context=kind-forge | head",
    "kubectl version --client", "kubectl kustomize apps/shop", "helm template ./chart",
    "helm --kube-context kind-forge list", "kind create cluster --name forge",
    "kind delete cluster --name=forge", "kind get clusters", "docker rm -f forge-lookup",
    "docker compose -p forge down",
]
BLOCKED = [
    "kubectl get pods", "kubectl --context prod delete ns shop", "cd /tmp && kubectl apply -f x.yaml",
    "KUBECONFIG=/tmp/k kubectl get pods", "sudo kubectl get nodes", "/usr/bin/kubectl get nodes",
    "kubectl --context kind-forge get ns; kubectl delete ns shop", "echo $(kubectl get pods)",
    "helm uninstall shop", "kind delete cluster", "kind delete clusters --all",
    "docker system prune -af", "docker volume prune", "docker stop web", "docker rm -f forge-a web",
    "docker container rm web", "docker stop $(docker ps -q)", "docker compose down",
]


class GuardTest(unittest.TestCase):
    def test_allowed(self):
        for command in ALLOWED:
            with self.subTest(command):
                self.assertIsNone(guard.problem(command))

    def test_blocked(self):
        for command in BLOCKED:
            with self.subTest(command):
                self.assertIsNotNone(guard.problem(command))
