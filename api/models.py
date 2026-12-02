# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class CloAccesorio(models.Model):
    acc_id = models.AutoField(primary_key=True, db_comment='Id')
    acc_fktipoaccesorio = models.ForeignKey('CloTipoAccesorio', models.DO_NOTHING, db_column='acc_fktipoAccesorio', db_comment='TipoAccesorio')  # Field name made lowercase.
    acc_fkmaterial = models.ForeignKey('CloMaterial', models.DO_NOTHING, db_column='acc_fkmaterial', db_comment='Material')

    class Meta:
        managed = False
        db_table = 'clo_accesorio'


class CloCalcetin(models.Model):
    cal_id = models.AutoField(primary_key=True, db_comment='Id')
    cal_fklongitud = models.ForeignKey('CloLongitud', models.DO_NOTHING, db_column='cal_fklongitud', db_comment='Longitud')
    cal_fkropa = models.ForeignKey('CloRopa', models.DO_NOTHING, db_column='cal_fkropa', db_comment='Ropa')

    class Meta:
        managed = False
        db_table = 'clo_calcetin'


class CloCalzado(models.Model):
    cal_id = models.AutoField(primary_key=True, db_comment='Id')
    cal_fksuela = models.ForeignKey('CloSuela', models.DO_NOTHING, db_column='cal_fksuela', db_comment='Suela')
    cal_fkropa = models.ForeignKey('CloRopa', models.DO_NOTHING, db_column='cal_fkropa', db_comment='Ropa')

    class Meta:
        managed = False
        db_table = 'clo_calzado'


class CloCamisa(models.Model):
    cam_id = models.AutoField(primary_key=True, db_comment='Id')
    cam_manga = models.CharField(max_length=255, db_comment='Manga')
    cam_fkcuello = models.ForeignKey('CloCuello', models.DO_NOTHING, db_column='cam_fkcuello', db_comment='Cuello')
    cam_fkropa = models.ForeignKey('CloRopa', models.DO_NOTHING, db_column='cam_fkropa', db_comment='Ropa')
    cam_fkmanga = models.ForeignKey('CloManga', models.DO_NOTHING, db_column='cam_fkmanga', db_comment='Manga')

    class Meta:
        managed = False
        db_table = 'clo_camisa'


class CloCinturon(models.Model):
    cin_id = models.AutoField(primary_key=True, db_comment='Id')
    cin_hebilla = models.CharField(max_length=255, db_comment='Hebilla')
    cin_fkaccesorio = models.ForeignKey(CloAccesorio, models.DO_NOTHING, db_column='cin_fkaccesorio', db_comment='Accesorio')

    class Meta:
        managed = False
        db_table = 'clo_cinturon'


class CloColor(models.Model):
    col_id = models.AutoField(primary_key=True, db_comment='Id')
    col_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_color'


class CloCuello(models.Model):
    cue_id = models.AutoField(primary_key=True, db_comment='Id')
    cue_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_cuello'


class CloEstado(models.Model):
    est_id = models.AutoField(primary_key=True, db_comment='Id')
    est_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_estado'


class CloLongitud(models.Model):
    lon_id = models.AutoField(primary_key=True, db_comment='Id')
    lon_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_longitud'


class CloManga(models.Model):
    man_id = models.AutoField(primary_key=True, db_comment='Id')
    man_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_manga'


class CloMarca(models.Model):
    mar_id = models.AutoField(primary_key=True, db_comment='Id')
    mar_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_marca'


class CloMaterial(models.Model):
    mat_id = models.AutoField(primary_key=True, db_comment='Id')
    mat_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_material'


class CloPlayera(models.Model):
    pla_id = models.AutoField(primary_key=True, db_comment='Id')
    pla_fkcuello = models.ForeignKey(CloCuello, models.DO_NOTHING, db_column='pla_fkcuello', db_comment='Cuello')
    pla_fkropa = models.ForeignKey('CloRopa', models.DO_NOTHING, db_column='pla_fkropa', db_comment='Ropa')

    class Meta:
        managed = False
        db_table = 'clo_playera'


class CloPulsera(models.Model):
    pul_id = models.AutoField(primary_key=True, db_comment='Id')
    pul_fktamanio = models.ForeignKey('CloTamanio', models.DO_NOTHING, db_column='pul_fktamanio', db_comment='Tamañio')
    pul_fkaccesorio = models.ForeignKey(CloAccesorio, models.DO_NOTHING, db_column='pul_fkaccesorio', db_comment='Accesorio')

    class Meta:
        managed = False
        db_table = 'clo_pulsera'


class CloReloj(models.Model):
    rel_id = models.AutoField(primary_key=True, db_comment='Id')
    rel_correa = models.CharField(max_length=255, db_comment='Correa')
    rel_fktamanio = models.ForeignKey('CloTamanio', models.DO_NOTHING, db_column='rel_fktamanio', db_comment='Tamañio')
    rel_fkaccesorio = models.ForeignKey(CloAccesorio, models.DO_NOTHING, db_column='rel_fkaccesorio', db_comment='Accesorio')

    class Meta:
        managed = False
        db_table = 'clo_reloj'


class CloRopa(models.Model):
    rop_id = models.AutoField(primary_key=True, db_comment='Id')
    rop_nombre = models.CharField(max_length=255, db_comment='Nombre')
    rop_fktiporopa = models.ForeignKey('CloTipoRopa', models.DO_NOTHING, db_column='rop_fktipoRopa', db_comment='TipoRopa')  # Field name made lowercase.
    rop_fktalla = models.ForeignKey('CloTalla', models.DO_NOTHING, db_column='rop_fktalla', db_comment='Talla')
    rop_fkcolor = models.ForeignKey(CloColor, models.DO_NOTHING, db_column='rop_fkcolor', db_comment='Color')
    rop_fkmarca = models.ForeignKey(CloMarca, models.DO_NOTHING, db_column='rop_fkmarca', db_comment='Marca')
    rop_fktela = models.ForeignKey('CloTela', models.DO_NOTHING, db_column='rop_fktela', db_comment='Tela')
    rop_cantidad = models.IntegerField(db_comment='Cantidad')
    rop_fechacompra = models.DateField(db_column='rop_fechaCompra', db_comment='FechaCompra')  # Field name made lowercase.
    rop_fkestado = models.ForeignKey(CloEstado, models.DO_NOTHING, db_column='rop_fkestado', db_comment='Estado')

    class Meta:
        managed = False
        db_table = 'clo_ropa'


class CloSuela(models.Model):
    sue_id = models.AutoField(primary_key=True, db_comment='Id')
    sue_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_suela'


class CloTalla(models.Model):
    tal_id = models.AutoField(primary_key=True, db_comment='Id')
    tal_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_talla'


class CloTamanio(models.Model):
    tam_id = models.AutoField(primary_key=True, db_comment='Id')
    tam_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_tamanio'


class CloTela(models.Model):
    tel_id = models.AutoField(primary_key=True, db_comment='Id')
    tel_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_tela'


class CloTipoAccesorio(models.Model):
    tipacc_id = models.AutoField(primary_key=True, db_comment='Id')
    tipacc_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_tipo_accesorio'


class CloTipoRopa(models.Model):
    tiprop_id = models.AutoField(primary_key=True, db_comment='Id')
    tiprop_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'clo_tipo_ropa'
