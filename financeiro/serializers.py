from rest_framework import serializers
from financeiro.models import Transaction
from django.contrib.auth.models import User

#controla o que será retornado do User
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields =[
            'id',
            'username',
        ]


class TransactionSerializer(serializers.ModelSerializer): #serializer criado baseado no model
    #Isso retorna apenas o id do usuário.
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Transaction
        fields = [
            'id',
            'tipo',
            'valor',
            'descricao',
            'data_transacao',
            'user'
        ]

    #validar se valor é negativo ou não
    def validate_valor(self, value):
        if value <= 0:
            raise serializers.ValidationError('Valor invalido')
        return value

    #validar tipo da transação
    def validate_tipo(self, value):
        if value not in ['entrada', 'saida']:
            raise serializers.ValidationError('Tipo invalido')
        return value

    #validar descrição
    def validate_descricao(self, value):
        if value == '' or value is None:
            raise serializers.ValidationError('A descrição não poder ser vazia.')
        return value

    #Se a operação for de saída o valor deve ser maior que zero
    def validate(self, data):
        if data['tipo'] == 'saida' and data['valor'] <= 0:
            raise serializers.ValidationError('Valor invalido! Transações de saída devem ter valor maior que zero.')
        return data



    #função para garantir que toda transação seja criada automaticaente para o usuário logado
    def create(self, validated_data):
        """
        Sobrescreve o método padrão de criação do serializer.

        Esta função garante que toda transação criada seja automaticamente
        associada ao usuário autenticado que fez a requisição, sem depender
        do front-end para enviar o campo `user`.

        Passo a passo:
        1. O serializer recebe os dados validados do payload (`validated_data`).
        2. O campo `user` é forçado a ser o usuário presente em `self.context['request'].user`,
           ou seja, o usuário logado no momento da requisição.
        3. Chama o método `super().create(validated_data)` para criar a instância
           do modelo `Transaction` com os dados ajustados.

        Benefícios:
        - Segurança: impede que o cliente manipule o dono da transação enviando outro `user_id`.
        - Praticidade: o front-end só precisa enviar os dados da transação (`tipo`, `valor`, `descricao`).
        - Consistência: garante que cada transação esteja vinculada ao usuário correto.
        """
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
