git branch feat/csv-export
git branch fix/timeout-typo
git commit -q --allow-empty -m "chore: tidy imports"
git branch feat/retry-headers
git branch chore/bump-deps
git commit -q --allow-empty -m "docs: note the page size"
git checkout -q -b spike/retry-queue
printf '# ABOUTME: Sketch of a retry queue for failed dispatches.\n# ABOUTME: Not wired into courier yet.\nQUEUE = []\n' > src/retry_queue.py
git add src/retry_queue.py
git commit -q -m "feat: sketch the retry queue"
git checkout -q main
