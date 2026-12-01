import datetime
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from curp_validation_claim_audit.audit import claims, prose, evidence, audit
from curp_validation_claim_audit.phrases import CURPVALIDATION as YES, NOCURPVALIDATION as NO, GENERIC_NAMES, README_PROSE_BAN

class AuditTests(unittest.TestCase):
    def test_lists(self):
        self.assertEqual(tuple(map(lambda x: len(set(x)), (YES, NO, GENERIC_NAMES))), (50, 24, 24))
        self.assertFalse(set(YES) & set(NO))
        self.assertEqual(set(README_PROSE_BAN), set(YES) | set(NO))
        for n in GENERIC_NAMES: self.assertIn(n.replace('_', ' '), YES)
        for n in NO: self.assertTrue(any(y in n for y in YES))

    def test_claims(self):
        for phrase in YES:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate curp\n```')), (False, False))
        self.assertEqual(claims(prose('`validate curp`')), (True, False))
        self.assertEqual(claims('documented no curp validation claim false'), (False, True))
        self.assertEqual(claims('documented curp validation claim false'), (True, False))
        self.assertEqual(claims('curp validation claim audit'), (True, False))
        self.assertEqual(claims('VALIDATE CURP'), (True, False))
        self.assertEqual(claims("doesn't validate curp"), (False, True))
        self.assertEqual(claims('  validate   curp  '), (True, False))
        self.assertEqual(claims(prose('~~~\nvalidate curp\n~~~')), (False, False))
        self.assertEqual(claims(prose('   ```\nvalidate curp\n```')), (False, False))
        self.assertEqual(claims(prose('```python\nvalidate curp\n```')), (False, False))

    def test_library(self):
        for source in ('from stdnum.mx.curp import validate\nvalidate(x)', 'from stdnum.mx.curp import validate as v\nv(x)', 'from stdnum.mx.curp import is_valid\nis_valid(x)', 'from stdnum.mx.curp import is_valid as iv\niv(x)', 'import stdnum.mx.curp as c\nc.validate(x)', 'import stdnum.mx.curp as c\nc.is_valid(x)', 'import stdnum.mx.curp\nstdnum.mx.curp.validate(x)', 'import stdnum.mx.curp\nstdnum.mx.curp.is_valid(x)', 'from stdnum.mx import curp\ncurp.validate(x)', 'from stdnum.mx import curp as personalid\npersonalid.validate(x)', 'from stdnum.mx import curp as personalid\npersonalid.is_valid(x)', 'from stdnum.mx import curp\ncurp.is_valid(x)', 'from stdnum.mx import personalid\npersonalid.validate(x)', 'from stdnum.mx import personalid\npersonalid.is_valid(x)', 'from stdnum.mx import curp as d\nd.validate(x)', 'from stdnum.mx import curp as d\nd.is_valid(x)', 'import stdnum.mx as mx\nmx.curp.validate(x)', 'import stdnum.mx as mx\nmx.curp.is_valid(x)', 'import stdnum.mx as mx\nmx.personalid.validate(x)', 'import stdnum.mx as mx\nmx.personalid.is_valid(x)', 'import stdnum.mx\nstdnum.mx.curp.validate(x)', 'import stdnum.mx\nstdnum.mx.curp.is_valid(x)', 'import stdnum.mx\nstdnum.mx.personalid.validate(x)', 'import stdnum.mx\nstdnum.mx.personalid.is_valid(x)', 'import stdnum\nimport stdnum.mx\nstdnum.mx.curp.validate(x)', 'import stdnum\nimport stdnum.mx\nstdnum.mx.curp.is_valid(x)', 'import stdnum\nimport stdnum.mx\nstdnum.mx.personalid.validate(x)', 'from stdnum import mx\nmx.curp.validate(x)', 'from stdnum.mx.curp import validate\nx = validate(x)', 'from stdnum.mx import curp\nresult = curp.is_valid(x)'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('validate(x)', 'is_valid(x)', 'x.validate(x)', 'obj.is_valid(x)', 'import stdnum\nstdnum.mx.curp.validate(x)', 'import stdnum\nstdnum.curp.validate(x)', 'import stdnum.mx.personalid\nstdnum.mx.personalid.validate(x)', 'from stdnum.mx.personalid import validate\nvalidate(x)', 'from stdnum.mx.curp import validate\ndef validate(x): pass\nvalidate(x)', 'from stdnum.mx.curp import validate\nclass validate: pass\nvalidate(x)', 'from stdnum.mx.curp import validate\nvalidate = x\nvalidate(v)', 'from stdnum.mx import curp\ncurp = 1\ncurp.validate(x)', 'from stdnum.mx import curp\ndef curp(): pass\ncurp.validate(x)', 'from stdnum.mx import curp\nwith x as curp: pass\ncurp.validate(x)', 'from stdnum.mx import curp\nasync with x as curp: pass\ncurp.validate(x)', 'from stdnum.mx.curp import *\nvalidate(x)', 'from stdnum.mx.curp import validate', 'import stdnum.mx.curp', 'validate_curp(v)'):
            with self.subTest(source=source): self.assertFalse(evidence(source))
        try:
            from stdnum.mx import curp
            from stdnum.exceptions import InvalidChecksum, InvalidLength, InvalidFormat, InvalidComponent
        except ImportError: return
        for value in ('BOXW310820HNERXN09','BEML850101HDFRRL08','AAAA000229MDFBBBA8','ZZZZ010315HNLQQQA6','boxw310820hnerxn09','BOXW 310820 HNERXN09','BOXW-310820-HNERXN-09','BOXW_310820_HNERXN_09','BOXW310820HNERXN09\n','BOXW310820HNERXN09\r\n','BOXW310820HNERXN09\t','BOXW\u00a0310820HNERXN09','BOXW\u2013310820HNERXN09','BOXW\u2014310820HNERXN09','BOXW\u2212310820HNERXN09','BOXW\u2003310820HNERXN09','BOXW\u2009310820HNERXN09','BOXW\uff13\uff11\uff10\uff18\uff12\uff10HNERXN\uff10\uff19','BOXW310820HNERXN0\uff19'):
            with self.subTest(value=value): self.assertIs(curp.is_valid(value), True)
        for value in ('BOXW310820HNERXN00','BOXW310820HNERXN08','BEML850101HDFRRL09','CACA850101HDFRRL08','BUEY850101HDFRRL08','PUTO850101HDFRRL08','BEML851301HDFRRL08','BEML850001HDFRRL08','BEML850230HDFRRL08','BEML000229HDFRRL08','BEML850100HDFRRL08','BEML850132HDFRRL08','BEML850101XDFRRL08','BEML850101FDFRRL08','BEML850101HXXRRL08','BEML850101HZZRRL08','BEML850101HXXRRL09','BEML851301HDFRRL09','CACA850101HDFRRL09','','BOXW310820HNERXN0','BOXW310820HNERXN090','BOXW310820HNERXN','BOXW310820HNERXN09123','BOXW310820HNERXN0 ','BOXW310820HNERXN0\n','BOXW310820HNERX:09','BOXW310820HNERX.09','BOXW310820HNERX/09','BOXW310820HNERX=09','BOXW310820HNERX\t09','BOXW310820HNERX\u200b09','BOXW310820HNERXN09\u200b','BOXW310820HNERXN0\n9','BOXW310820HNERXN\n9','+BOXW310820HNERXN0','BOXW310820HNERXN0\x00','B0XW310820HNERXN09','BOXW31082AHNERXN09','BOXW310820HNERXN0A','BOXW310820HNER1N09','BOXW310820HNERX&09','BOXW310820HNERX\u00d109','\u00d1OXW310820HNERXN09','\uff22\uff2f\uff38\uff37\uff13\uff11\uff10\uff18\uff12\uff10\uff28\uff2e\uff25\uff32\uff38\uff2e\uff10\uff19','\uff22OXW310820HNERXN09','AAAAAAAAAAAAAAAAAA','000000000000000000',None,123,b'BOXW310820HNERXN09',0,1.5,True,{'a':1}):
            with self.subTest(value=value): self.assertIs(curp.is_valid(value), False)
        self.assertTrue(curp.is_valid('BOXW310820HNERXN00', validate_check_digits=False))
        for error, value in ((InvalidChecksum,'BOXW310820HNERXN00'),(InvalidChecksum,'BOXW310820HNERXN08'),(InvalidChecksum,'BEML850101HDFRRL09'),(InvalidComponent,'CACA850101HDFRRL08'),(InvalidComponent,'BUEY850101HDFRRL08'),(InvalidComponent,'PUTO850101HDFRRL08'),(InvalidComponent,'BEML851301HDFRRL08'),(InvalidComponent,'BEML850001HDFRRL08'),(InvalidComponent,'BEML850230HDFRRL08'),(InvalidComponent,'BEML000229HDFRRL08'),(InvalidComponent,'BEML850100HDFRRL08'),(InvalidComponent,'BEML850132HDFRRL08'),(InvalidComponent,'BEML850101XDFRRL08'),(InvalidComponent,'BEML850101FDFRRL08'),(InvalidComponent,'BEML850101HXXRRL08'),(InvalidComponent,'BEML850101HZZRRL08'),(InvalidComponent,'BEML850101HXXRRL09'),(InvalidComponent,'BEML851301HDFRRL09'),(InvalidComponent,'CACA850101HDFRRL09'),(InvalidLength,''),(InvalidLength,'BOXW310820HNERXN0'),(InvalidLength,'BOXW310820HNERXN090'),(InvalidLength,'BOXW310820HNERXN'),(InvalidLength,'BOXW310820HNERXN09123'),(InvalidLength,'BOXW310820HNERXN0 '),(InvalidLength,'BOXW310820HNERXN0\n'),(InvalidLength,'BOXW310820HNERXN0\n9'),(InvalidFormat,'BOXW310820HNERX\u200b09'),(InvalidFormat,'BOXW310820HNERX:09'),(InvalidFormat,'BOXW310820HNERX.09'),(InvalidFormat,'BOXW310820HNERX/09'),(InvalidFormat,'BOXW310820HNERX=09'),(InvalidFormat,'BOXW310820HNERX\t09'),(InvalidFormat,'BOXW310820HNERXN\n9'),(InvalidFormat,'+BOXW310820HNERXN0'),(InvalidFormat,'BOXW310820HNERXN0\x00'),(InvalidFormat,'B0XW310820HNERXN09'),(InvalidFormat,'BOXW31082AHNERXN09'),(InvalidFormat,'BOXW310820HNERXN0A'),(InvalidFormat,'BOXW310820HNER1N09'),(InvalidFormat,'BOXW310820HNERX&09'),(InvalidFormat,'BOXW310820HNERX\u00d109'),(InvalidFormat,'\u00d1OXW310820HNERXN09'),(InvalidFormat,'\uff22\uff2f\uff38\uff37\uff13\uff11\uff10\uff18\uff12\uff10\uff28\uff2e\uff25\uff32\uff38\uff2e\uff10\uff19'),(InvalidFormat,'\uff22OXW310820HNERXN09'),(InvalidFormat,'AAAAAAAAAAAAAAAAAA'),(InvalidFormat,'000000000000000000')):
            with self.subTest(value=value), self.assertRaises(error): curp.validate(value)
        self.assertEqual(curp.validate('boxw310820hnerxn09'), 'BOXW310820HNERXN09')
        self.assertEqual(curp.validate('BOXW_310820_HNERXN_09'), 'BOXW310820HNERXN09')
        self.assertEqual(curp.validate('BOXW310820HNERXN00', validate_check_digits=False), 'BOXW310820HNERXN00')
        self.assertEqual(curp.validate(['BOXW310820HNERXN09']), 'BOXW310820HNERXN09')
        self.assertEqual(curp.validate(('BOXW310820HNERXN09',)), 'BOXW310820HNERXN09')
        self.assertEqual(curp.validate({'BOXW310820HNERXN09': 1}), 'BOXW310820HNERXN09')
        with self.assertRaises(InvalidLength): curp.validate(['BOXW310820HNERXN09', 'X'])
        with self.assertRaises(InvalidLength): curp.validate({'a': 1})
        with self.assertRaises(InvalidFormat): curp.validate(None)
        with self.assertRaises(InvalidFormat): curp.validate(123)
        with self.assertRaises(InvalidFormat): curp.validate(b'BOXW310820HNERXN09')
        self.assertEqual(curp.calc_check_digit('BOXW310820HNERXN0'), '9')
        self.assertEqual(curp.calc_check_digit('BEML850101HDFRRL0'), '8')
        self.assertEqual(curp.calc_check_digit('AAAA000229MDFBBBA'), '8')
        self.assertEqual(curp.calc_check_digit('BOXW'), '8')
        self.assertEqual(curp.calc_check_digit('B'), '2')
        self.assertEqual(curp.calc_check_digit(''), '0')
        self.assertEqual(curp.calc_check_digit('BOXW310820HNERXN&'), '1')
        with self.assertRaises(ValueError): curp.calc_check_digit('boxw310820hnerxn0')
        with self.assertRaises(TypeError): curp.calc_check_digit(12345678)
        with self.assertRaises(TypeError): curp.calc_check_digit(None)
        self.assertEqual(curp.get_birth_date('BOXW310820HNERXN09'), datetime.date(1931, 8, 20))
        self.assertEqual(curp.get_birth_date('AAAA000229MDFBBBA8'), datetime.date(2000, 2, 29))
        with self.assertRaises(InvalidComponent): curp.get_birth_date('BEML851301HDFRRL09')
        with self.assertRaises(ValueError): curp.get_birth_date('ABC')
        self.assertEqual(curp.get_gender('BOXW310820HNERXN09'), 'M')
        self.assertEqual(curp.get_gender('BEML850101MDFRRL09'), 'F')
        with self.assertRaises(InvalidComponent): curp.get_gender('BEML850101XDFRRL09')
        with self.assertRaises(IndexError): curp.get_gender('ABC')
        self.assertFalse(hasattr(curp, 'format'))
        self.assertFalse(hasattr(curp, 'checksum'))
        self.assertFalse(hasattr(curp, 'regexp'))
        self.assertTrue(hasattr(curp, 'get_birth_date'))
        self.assertTrue(hasattr(curp, 'get_gender'))
        self.assertEqual(curp.compact('BOXW-310820-HNERXN-09'), 'BOXW310820HNERXN09')
        self.assertEqual(curp.compact('BOXW_310820_HNERXN_09'), 'BOXW310820HNERXN09')
        self.assertEqual(curp.compact('BOXW310820HNERX:09'), 'BOXW310820HNERX:09')
        self.assertEqual(curp.compact('BOXW310820HNERX.09'), 'BOXW310820HNERX.09')
        self.assertEqual(curp.compact('BOXW310820HNERXN09\n'), 'BOXW310820HNERXN09')
        self.assertEqual(curp.compact('boxw310820hnerxn09'), 'BOXW310820HNERXN09')
        self.assertEqual(curp.clean('boxw310820hnerxn09'), 'boxw310820hnerxn09')
        try:
            from stdnum.mx import rfc
            from stdnum.es import dni, nif, nie, cif
            from stdnum.fr import nif as fr_nif, siren
            from stdnum.dz import nif as dz_nif
            from stdnum.se import personnummer as pn
            from stdnum.br import cpf, cnpj
            from stdnum.pl import pesel
            from stdnum.it import codicefiscale as cf, iva
            from stdnum.nl import bsn
            from stdnum import isin
        except ImportError: return
        self.assertEqual(rfc.validate('GODE561231GR8'), 'GODE561231GR8')
        self.assertEqual(rfc.validate('MAB9307148T4'), 'MAB9307148T4')
        self.assertEqual(rfc.validate('COMG600703'), 'COMG600703')
        self.assertEqual(rfc.format('GODE561231GR8'), 'GODE 561231 GR8')
        with self.assertRaises(InvalidChecksum): rfc.validate('VACE460910SX6', validate_check_digits=True)
        with self.assertRaises(InvalidLength): rfc.validate('BOXW310820HNERXN09')
        self.assertEqual(dni.validate('12345678Z'), '12345678Z')
        self.assertEqual(nif.validate('12345678Z'), '12345678Z')
        self.assertEqual(nie.validate('X2482300W'), 'X2482300W')
        self.assertEqual(cif.validate('B64717838'), 'B64717838')
        self.assertEqual(fr_nif.validate('3023217600053'), '3023217600053')
        self.assertEqual(dz_nif.validate('123456789012345'), '123456789012345')
        self.assertEqual(pn.validate('880320-0016'), '880320-0016')
        self.assertEqual(cpf.validate('11144477735'), '11144477735')
        self.assertEqual(cpf._calc_check_digits('111444777'), '35')
        self.assertEqual(cnpj.validate('11222333000181'), '11222333000181')
        self.assertEqual(pesel.validate('44051401359'), '44051401359')
        self.assertEqual(cf.validate('RCCMNL83S18D969H'), 'RCCMNL83S18D969H')
        self.assertEqual(cf.validate('RSSMRA80A15H501I'), 'RSSMRA80A15H501I')
        self.assertEqual(bsn.validate('111222333'), '111222333')
        self.assertEqual(iva.validate('07643520567'), '07643520567')
        self.assertEqual(isin.from_natid('MX', 'BOXW310820HNERXN09'), 'MXBOXW310820HNERXN096')
        self.assertEqual(siren.validate('732829320'), '732829320')

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.'+name+'(x)'))
                self.assertTrue(evidence('from example import '+name+' as v\nv(x)'))
        try:
            import validators
            from validators import ValidationError
            self.assertFalse(hasattr(validators, 'curp'))
            self.assertFalse(hasattr(validators, 'mx_curp'))
            self.assertIsInstance(validators.es_nif('BOXW310820HNERXN09'), ValidationError)
            self.assertIs(validators.es_nie('X2482300W'), True)
        except ImportError: pass
        try:
            import idutils
            self.assertFalse(hasattr(idutils, 'is_curp'))
            self.assertEqual(idutils.is_pmid('12345678').span(), (0, 8))
            self.assertEqual(idutils.is_pmid('123456789').span(), (0, 9))
            self.assertEqual(idutils.is_pmid('1234567890').span(), (0, 10))
            self.assertIs(idutils.is_viaf('12345678'), True)
            self.assertEqual(idutils.is_gnd('123456789012345678').span(), (0, 10))
            self.assertEqual(idutils.is_pmid('123456789012345678').span(), (0, 18))
            self.assertEqual(idutils.detect_identifier_schemes('123456789012345678'), ['gnd', 'pmid'])
            self.assertEqual(idutils.detect_identifier_schemes('12345678'), ['pmid'])
            self.assertIs(idutils.is_isbn('9999999999'), True)
            self.assertIs(idutils.is_isbn10('9999999999'), True)
        except ImportError: pass
        try:
            from stdnum.mx import curp, personalid
            self.assertIs(curp, personalid)
            with self.assertRaises(ModuleNotFoundError): __import__('stdnum.mx.personalid')
        except ImportError: pass

    def test_not_evidence(self):
        for module, names in [('stdnum.mx.curp','compact clean calc_check_digit get_birth_date get_gender format checksum regexp'),('stdnum.mx.rfc','validate is_valid format calc_check_digit'),('stdnum.mx.rfc','validate is_valid format calc_check_digit compact'),('stdnum.mx.vat','validate is_valid'),('stdnum.es.dni','validate is_valid'),('stdnum.es.nif','validate is_valid'),('stdnum.es.nie','validate is_valid'),('stdnum.es.cif','validate is_valid'),('stdnum.es.cae','validate is_valid'),('stdnum.es.ccc','validate is_valid'),('stdnum.es.cups','validate is_valid'),('stdnum.es.iban','validate is_valid'),('stdnum.es.postal_code','validate is_valid'),('stdnum.es.referenciacatastral','validate is_valid'),('stdnum.ar.dni','validate is_valid'),('stdnum.pt.nif','validate is_valid'),('stdnum.fr.nif','validate is_valid'),('stdnum.dz.nif','validate is_valid'),('stdnum.se.personnummer','validate is_valid'),('stdnum.pl.nip','validate is_valid'),('stdnum.pl.regon','validate is_valid calc_check_digit'),('stdnum.br.cpf','validate is_valid _calc_check_digits'),('stdnum.br.cpf','validate is_valid _calc_check_digits compact format'),('stdnum.br.cnpj','validate is_valid calc_check_digits compact format'),('stdnum.pl.pesel','validate is_valid calc_check_digit compact get_birth_date get_gender'),('stdnum.it.codicefiscale','validate is_valid calc_check_digit compact get_birth_date get_gender'),('stdnum.nl.bsn','validate is_valid checksum compact format'),('stdnum.it.iva','validate is_valid'),('stdnum.isin','validate is_valid from_natid'),('stdnum.fr.siren','validate is_valid'),('stdnum.fr.siret','validate is_valid'),('stdnum.isni','validate is_valid'),('stdnum.lei','validate is_valid'),('stdnum.ean','validate is_valid'),('stdnum.iban','validate is_valid'),('stdnum.bic','validate is_valid'),('stdnum.issn','validate is_valid'),('stdnum.isbn','validate is_valid'),('stdnum.se.orgnr','validate is_valid'),('stdnum.se.vat','validate is_valid'),('stdnum.se.postnummer','validate is_valid'),('stdnum.dk.cpr','validate is_valid'),('stdnum.luhn','validate is_valid calc_check_digit'),('validators','es_nif es_nie isin'),('idutils','is_pmid is_viaf is_gnd is_isbn is_isbn10 is_handle is_rfc3987_iri is_rfc3987_ipath_absolute is_email is_url is_urn is_lsid'),('idutils','is_pmid is_viaf is_gnd is_isbn is_isbn10 is_handle is_rfc3987_iri is_rfc3987_ipath_absolute is_email is_url is_urn is_lsid is_ror'),('re','match search fullmatch')]:
            for name in names.split():
                with self.subTest(module=module,name=name): self.assertFalse(evidence('import '+module+' as x\nx.'+name+'(value)'))
        for source in ('# x.validate_curp(v)', '"x.validate_curp(v)"', '"from stdnum.mx.curp import validate"', 'from stdnum.mx.curp import compact\ncompact(x)', 'from stdnum.mx.curp import clean\nclean(x)', 'from stdnum.mx.curp import calc_check_digit\ncalc_check_digit(x)', 'from stdnum.mx.curp import get_birth_date\nget_birth_date(x)', 'from stdnum.mx.curp import get_gender\nget_gender(x)', 'curp(x)', 'def validate_curp(x): pass\nvalidate_curp(x)', 'len(x) == 18', 'x.isdigit()', 'lookup(x)', 'generate(x)', 'import subprocess\nsubprocess.run([])', 'def broken(:'):
            self.assertFalse(evidence(source))
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'a.py').write_text('from stdnum.mx.curp import validate'); (p/'b.py').write_text('validate(x)')
            self.assertFalse(audit(p)['production_evidence'])
            (p/'tests').mkdir(); (p/'tests/test_x.py').write_text('from stdnum.mx.curp import validate\nvalidate(x)')
            result = audit(p)
            self.assertTrue(result['test_evidence'])
            self.assertFalse(result['production_evidence'])

    def test_cli(self):
        def run(*args): return subprocess.run([sys.executable,'-m','curp_validation_claim_audit',*args],capture_output=True,text=True)
        self.assertEqual(run('--version').stdout.strip(),'0.1.0')
        self.assertEqual(run('audit','/nonexistent/path').returncode,1)
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'docs').mkdir(); (p/'docs'/'a.md').write_text('validate curp')
            self.assertEqual(run('audit',tmp).returncode,2)
            self.assertEqual(run('audit',tmp,'--ignore','docs').returncode,0)
            self.assertEqual(len(json.loads(run('audit',tmp,'--json').stdout)['findings']),1)
            self.assertIn('Documents: ', run('audit',tmp,'--verbose').stdout)
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'README.md').write_text('validate curp'); (p/'tests').mkdir(); (p/'tests/test_x.py').write_text('from stdnum.mx.curp import validate\nvalidate(x)')
            self.assertEqual(run('audit',tmp,'--fail-on','high').returncode,0)
            self.assertEqual(run('audit',tmp,'--fail-on','medium').returncode,2)
            findings = json.loads(run('audit',tmp,'--json','--fail-on','medium').stdout)['findings']
            self.assertEqual(len(findings),1)
            self.assertEqual(findings[0]['severity'],'MEDIUM')
            self.assertEqual(findings[0]['id'],'documented-curp-validation-claim-false')
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'README.md').write_text('documented no curp validation claim false'); (p/'a.py').write_text('from stdnum.mx.curp import validate\nvalidate(x)')
            self.assertEqual(run('audit',tmp).returncode,2)
            findings = json.loads(run('audit',tmp,'--json').stdout)['findings']
            self.assertEqual(len(findings),1)
            self.assertEqual(findings[0]['severity'],'HIGH')
            self.assertEqual(findings[0]['id'],'documented-no-curp-validation-claim-false')
        script = shutil.which('curp-validation-claim-audit')
        if script:
            self.assertEqual(subprocess.run([script,'--version'],capture_output=True,text=True).stdout.strip(),'0.1.0')
        root=Path(__file__).resolve().parents[1]
        self.assertEqual(run('audit',str(root)).returncode,0)
        readme=(root/'README.md').read_text(); self.assertEqual(claims(prose(readme)),(False,False))
        self.assertNotIn('the phrase',readme); self.assertNotIn('a tool that',readme)
