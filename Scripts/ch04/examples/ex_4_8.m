% Example 4.8 - Lineweaver-Burk and non-linear regression
CS = [0.5 1 2 4 8 16 32]';                         % mmol/L
r  = [.0231 .0388 .0680 .0980 .1373 .1584 .1796]';
% Lineweaver-Burk: 1/r = 1/rmax + (KM/rmax) (1/CS)
c = polyfit(1./CS, 1./r, 1);
rmax = 1/c(2);  KM = c(1)/c(2);
fprintf('LB : rmax = %.3f, KM = %.2f\n', rmax, KM)
% non-linear least squares (Levenberg-Marquardt)
mm = @(q, C) q(1)*C./(q(2) + C);
opt = optimoptions('lsqcurvefit', 'Algorithm', 'levenberg-marquardt');
q = lsqcurvefit(mm, [rmax KM], CS, r, [], [], opt);
fprintf('NLR: rmax = %.3f, KM = %.2f\n', q)
