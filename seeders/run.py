"""
Script para executar o seed do banco de dados com verificações adicionais.
"""

import sys
from os import walk
from pathlib import Path

from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemyseed import Seeder, load_entities_from_json

from app.core.db.db_config import string_connection
from app.infrastructure.database.connection import ConnectionSqlAlchemy

# Adicionar o diretório raiz ao path
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))


def check_database_connection(session: Session) -> bool:
    """Verificar se a conexão com o banco está funcionando"""
    try:
        session.execute(text("SELECT 1"))
        print("✅ Conexão com banco de dados OK")
        return True
    except Exception as e:
        print(f"❌ Erro na conexão com banco: {e}")
        return False


def run_seed():
    """Executar o seed do banco de dados"""
    db = ConnectionSqlAlchemy(string_connection=string_connection)

    with db.get_session() as session:
        try:
            print("🚀 Iniciando processo de seed...")

            # Executar seed
            if not check_database_connection(session=session):
                return False

            seeder = Seeder(session)

            print("📂 Carregando dados do arquivo JSON...")
            print("=" * 100)
            path_seeders = f"{root_dir}/seeders/seed_data"
            statistics_data = {}

            for path in walk(path_seeders):
                for file in path[2]:
                    if file.endswith(".json"):
                        print(f"📁 Processando arquivo: {file}")
                        file_path = Path(path[0]) / file
                        entities = load_entities_from_json(str(file_path))
                        statistics_data[file] = {"inserted": 0, "errors": 0}

                        try:
                            print("💾 Inserindo entidades no banco...")
                            seeder.seed(entities=entities)

                            print("✅ Commitando transação...")
                            seeder.session.commit()
                            session.commit()

                            print("🎉 Seed executado com sucesso!")
                            statistics_data[file]["inserted"] = len(entities)

                        except Exception as e:
                            print(f"❌ Erro ao inserir entidades no banco: {e}")
                            statistics_data[file]["errors"] += 1
                            session.rollback()
                            print("🔄 Rollback executado")

                    print()
                    print("=" * 100)

            # Estatísticas
            print("📈 Estatísticas dos dados inseridos:")
            for file, stats in statistics_data.items():
                print(f"📁 {file}: {stats['inserted']} inseridos, {stats['errors']} erros")

            return True
        finally:
            session.close()


def main():
    """Função principal"""
    print("=" * 100)
    print("🌱 SEED DO BANCO DE DADOS - PORTAL FINANCEIRO NAGUMO")
    print("=" * 100)

    success = run_seed()

    print("=" * 100)
    if success:
        print("✅ SEED EXECUTADO COM SUCESSO!")
    else:
        print("❌ ERRO NA EXECUÇÃO DO SEED!")
        print("📋 Verifique os logs acima para mais detalhes")
        sys.exit(1)
    print("=" * 100)


if __name__ == "__main__":
    main()
