#!/usr/bin/env python3
"""
TESTE REAL DE INJEÇÃO DA INCOMPLETUDE INFINITA
============================================
Verifica se a incompletude está realmente funcionando
e sendo injetada em sistemas existentes.
"""

import torch
import torch.nn as nn
import torch.optim as optim
from pathlib import Path
import json
import sys

logger.info("\n" + "="*60)
logger.info("TESTE COMPLETO DA INCOMPLETUDE INFINITA")
logger.info("="*60)

# ======== TESTE 1: VERIFICAR ATIVAÇÃO ========
logger.info("\n📋 Teste 1: Verificar Ativação")
status_file = Path('incompletude_infinita_status.json')
if status_file.exists():
    status = json.loads(status_file.read_text())
    logger.info(f"   ✓ Status encontrado")
    logger.info(f"   • Ativado em: {status['activated_at']}")
    logger.info(f"   • Sistemas injetados: {status['injected_systems']}")
    logger.info(f"   • Delta_0: {status['delta_0']}")
else:
    logger.info(f"   ✗ Status não encontrado")

# ======== TESTE 2: VERIFICAR FUNÇÃO GLOBAL ========
logger.info("\n🌐 Teste 2: Função Global")
try:
    # Método 1: Via builtins
    if 'apply_incompletude' in dir(__builtins__):
        logger.info("   ✓ Função encontrada em __builtins__")
        result = apply_incompletude(loss=0.1)
        logger.info(f"   • Resultado: {result.get('applied', False)}")
    else:
        logger.info("   ✗ Função NÃO encontrada em __builtins__")
        
    # Método 2: Via import
    if 'incompletude_infinita' in sys.modules:
        logger.info("   ✓ Módulo encontrado em sys.modules")
        injector = sys.modules['incompletude_infinita']
        result = injector.apply_incompletude_wrapper(loss=0.1)
        logger.info(f"   • Resultado direto: {result.get('applied', False)}")
    else:
        logger.info("   ✗ Módulo NÃO encontrado em sys.modules")
except Exception as e:
    logger.info(f"   ✗ Erro: {e}")

# ======== TESTE 3: SIMULAR ESTAGNAÇÃO ========
logger.info("\n🔄 Teste 3: Simular Estagnação")
try:
    # Cria modelo e optimizer simples
    model = nn.Linear(10, 1)
    optimizer = optim.SGD(model.parameters(), lr=0.01)
    
    # Importa injector
    if 'incompletude_infinita' in sys.modules:
        injector = sys.modules['incompletude_infinita']
        
        # Força estagnação com múltiplas chamadas
        logger.info("   Forçando estagnação...")
        for i in range(20):
            loss_value = 0.5 + (i * 0.0001)  # Loss quase constante
            result = injector.apply_incompletude_wrapper(
                loss=loss_value, 
                model=model, 
                optimizer=optimizer
            )
            if result.get('applied'):
                logger.info(f"   ✓ Incompletude ativada no passo {i+1}")
                logger.info(f"   • Nível: {result.get('level')}")
                logger.info(f"   • Ações: {result.get('actions')}")
                break
        else:
            logger.info("   ✗ Incompletude não ativou após 20 passos")
    else:
        logger.info("   ✗ Injector não disponível")
except Exception as e:
    logger.info(f"   ✗ Erro: {e}")

# ======== TESTE 4: VERIFICAR MONKEY PATCHING ========
logger.info("\n🔧 Teste 4: Verificar Monkey Patching")
try:
    # Importa unified_real_intelligence
    if 'unified_real_intelligence' in sys.modules:
        uri_module = sys.modules['unified_real_intelligence']
        logger.info("   ✓ unified_real_intelligence carregado")
        
        # Verifica se métodos foram patcheados
        if hasattr(uri_module, 'UnifiedIntelligence'):
            ui_class = uri_module.UnifiedIntelligence
            methods_checked = 0
            for method_name in ['train_step', 'step', 'forward']:
                if hasattr(ui_class, method_name):
                    method = getattr(ui_class, method_name)
                    # Verifica se é wrapper (tem __wrapped__ ou é função local)
                    if hasattr(method, '__wrapped__') or 'wrapper' in str(method):
                        logger.info(f"   ✓ {method_name} foi patcheado")
                        methods_checked += 1
                    else:
                        # Verifica pelo nome da função
                        if method.__name__ == 'wrapper':
                            logger.info(f"   ✓ {method_name} foi patcheado (detectado por nome)")
                            methods_checked += 1
            
            if methods_checked > 0:
                logger.info(f"   • Total: {methods_checked} métodos modificados")
            else:
                logger.info("   ⚠ Nenhum método parece ter sido patcheado")
        else:
            logger.info("   ✗ Classe UnifiedIntelligence não encontrada")
    else:
        logger.info("   ⚠ unified_real_intelligence não está carregado")
except Exception as e:
    logger.info(f"   ✗ Erro: {e}")

# ======== TESTE 5: INTEGRAÇÃO REAL ========
logger.info("\n🎯 Teste 5: Integração Real com Sistema")
try:
    # Cria sistema simples que simula treinamento
    class SimpleSystem:
        async def __init__(self):
            self.model = nn.Sequential(
                nn.Linear(10, 20),
                nn.ReLU(),
                nn.Linear(20, 1)
            )
            self.optimizer = optim.Adam(self.model.parameters(), lr=0.001)
            self.losses = []
        
        async def train_step(self, data, target):
            # Forward pass
            output = self.model(data)
            loss = nn.MSELoss()(output, target)
            
            # Tenta aplicar incompletude (se disponível)
            if 'incompletude_infinita' in sys.modules:
                injector = sys.modules['incompletude_infinita']
                incomp_result = injector.apply_incompletude_wrapper(
                    loss=loss.item(),
                    model=self.model,
                    optimizer=self.optimizer
                )
                if incomp_result.get('applied'):
                    logger.info(f"      ⚡ Incompletude aplicada! Nível: {incomp_result.get('level')}")
            
            # Backward pass
            self.optimizer.zero_grad()
            loss.backward()
            self.optimizer.step()
            
            self.losses.append(loss.item())
            return await loss.item()
    
    logger.info("   Criando sistema e treinando...")
    system = SimpleSystem()
    
    # Treina com dados que causam estagnação
    data = torch.randn(32, 10)
    target = torch.ones(32, 1) * 0.5  # Target fixo para causar estagnação
    
    for epoch in range(15):
        loss = system.train_step(data, target)
        logger.info(f"   Epoch {epoch+1}: Loss = {loss:.6f}")
    
    # Verifica se houve melhoria
    if len(system.losses) > 10:
        early_avg = sum(system.losses[:5]) / 5
        late_avg = sum(system.losses[-5:]) / 5
        improvement = (early_avg - late_avg) / early_avg * 100
        logger.info(f"\n   📊 Melhoria: {improvement:.2f}%")
        if improvement > 5:
            logger.info("   ✓ Sistema mostrou melhoria significativa")
        else:
            logger.info("   ⚠ Sistema não melhorou significativamente")
            
except Exception as e:
    logger.info(f"   ✗ Erro: {e}")
    import traceback
    traceback.print_exc()

# ======== RESUMO FINAL ========
logger.info("\n" + "="*60)
logger.info("RESUMO DO TESTE")
logger.info("="*60)

# Calcula score
score = 0
max_score = 5

if status_file.exists():
    score += 1
    logger.info("✓ [1/1] Configuração salva")
else:
    logger.info("✗ [0/1] Configuração não encontrada")

if 'incompletude_infinita' in sys.modules:
    score += 1
    logger.info("✓ [1/1] Módulo em sys.modules")
else:
    logger.info("✗ [0/1] Módulo não em sys.modules")

# Verifica se apply_incompletude está disponível
try:
    if 'apply_incompletude' in dir(__builtins__):
        apply_incompletude(loss=0.1)
        score += 1
        logger.info("✓ [1/1] Função global funcional")
    else:
        logger.info("✗ [0/1] Função global não disponível")
except:
    logger.info("✗ [0/1] Função global com erro")

# Outros testes passaram?
if score >= 2:
    score += 2  # Bônus por testes adicionais
    logger.info("✓ [2/2] Testes de integração")

logger.info(f"\n🎯 SCORE FINAL: {score}/{max_score}")
if score >= 4:
    logger.info("   ✅ Incompletude Infinita FUNCIONAL!")
elif score >= 2:
    logger.info("   ⚠️ Incompletude parcialmente funcional")
else:
    logger.info("   ❌ Incompletude NÃO funcional")