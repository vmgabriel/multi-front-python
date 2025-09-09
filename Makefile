# =============================================================================
# CONFIGURACIÓN
# =============================================================================

UV = uv
HATCH = hatch

# =============================================================================
# DESARROLLO
# =============================================================================

.PHONY: dev
dev: ## 🚀 Configurar entorno de desarrollo (editable install)
	@echo "🔹 Creando entornos necesarios..."
	hatch env create default
	hatch env create qt
	hatch env create gtk
	hatch env create web
	@echo "🔹 Instalando paquete en modo editable..."
	$(HATCH) run dev
	@echo "✅ Entornos listos. Usa 'make run-qt', 'make run-gtk' o 'make run-web'"

.PHONY: shell
shell: ## 🐚 Abrir shell del entorno 'default'
	$(HATCH) shell

# =============================================================================
# EJECUCIÓN
# =============================================================================

.PHONY: run
run: ## ▶️ Ejecutar con detección automática (usa GUI_BACKEND)
	@echo "🔹 Ejecutando con detección automática de GUI..."
	$(HATCH) run python -m py_gui_everywhere.demo

.PHONY: run-qt
run-qt: ## 🖥 Ejecutar con Qt (entorno aislado)
	@echo "🔹 Ejecutando con Qt..."
	hatch run qt:run

.PHONY: run-gtk
run-gtk: ## 🖼 Ejecutar con GTK (entorno aislado)
	@echo "🔹 Ejecutando con GTK..."
	hatch run gtk:run

.PHONY: run-web
run-web: ## 🌐 Ejecutar con Web (entorno aislado)
	@echo "🔹 Ejecutando con Web..."
	hatch run web:run

# =============================================================================
# INSTALACIÓN DE DEPENDENCIAS (opcional, pero útil)
# =============================================================================

.PHONY: install-qt
install-qt: ## 🎨 Instalar dependencias de Qt
	$(UV) pip install ".[qt]"

.PHONY: install-gtk
install-gtk: ## 🎨 Instalar dependencias de GTK
	$(UV) pip install ".[gtk]"

.PHONY: install-web
install-web: ## 🌐 Instalar dependencias de Web
	$(UV) pip install ".[web]"

.PHONY: install-dev
install-dev: ## 💻 Instalar dependencias de desarrollo
	$(UV) pip install ".[dev]"

# =============================================================================
# PRUEBAS Y CALIDAD
# =============================================================================

.PHONY: test
test: ## 🧪 Ejecutar pruebas
	$(HATCH) run test

.PHONY: cov
cov: ## 📊 Cobertura
	$(HATCH) run cov

.PHONY: lint
lint: ## 🔍 Lint con ruff
	$(HATCH) run lint

.PHONY: fix
fix: ## ✨ Arreglar código
	$(HATCH) run fix

.PHONY: type-check
type-check: ## 🧠 MyPy
	$(HATCH) run type-check

.PHONY: check
check: lint type-check ## 🔎 Verificación completa

# =============================================================================
# LIMPIEZA
# =============================================================================

.PHONY: clean
clean: ## 🧹 Limpiar cachés
	find . -type d -name "__pycache__" -exec rm -rf {} + || true
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache/ .mypy_cache/ .coverage coverage.xml htmlcov/ .ruff_cache/
	rm -rf build/ dist/ *.egg-info/

.PHONY: clean-env
clean-env: clean ## 🧽 Limpiar entornos virtuales
	$(HATCH) env prune

# =============================================================================
# HELP
# =============================================================================

.PHONY: help
help: ## ❓ Mostrar ayuda
	@echo "🛠️  py-gui-everywhere - Comandos disponibles"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

# Default
.PHONY: default
default: help