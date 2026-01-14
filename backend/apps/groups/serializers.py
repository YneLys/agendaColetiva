from rest_framework import serializers
from .models import Group, GroupMember
from apps.accounts.serializers import UserSerializer


class GroupMemberSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = GroupMember
        fields = ('id', 'user', 'role', 'joined_at')
        read_only_fields = ('id', 'joined_at')


class GroupSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    members = GroupMemberSerializer(many=True, read_only=True)
    member_count = serializers.IntegerField(source='members.count', read_only=True)
    
    class Meta:
        model = Group
        fields = ('id', 'name', 'owner', 'members', 'member_count', 'created_at', 'updated_at')
        read_only_fields = ('id', 'owner', 'created_at', 'updated_at')


class GroupCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ('name',)
    
    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        group = Group.objects.create(**validated_data)
        # Add owner as admin member
        GroupMember.objects.create(
            group=group,
            user=validated_data['owner'],
            role='admin'
        )
        return group
